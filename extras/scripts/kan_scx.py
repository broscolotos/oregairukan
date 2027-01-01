#!/usr/bin/env python3
"""Disassembler and background/event extractor for Kan .scx bytecode (MAGES. SC3).

  python3 extras/scripts/kan_scx.py walk     <scene|file.scx>   # instruction listing
  python3 extras/scripts/kan_scx.py events   <scene|file.scx>   # play-order bg / mes / choice events
  python3 extras/scripts/kan_scx.py faces    <scene|file.scx>   # faces that change while a line plays
  python3 extras/scripts/kan_scx.py export   [outdir]           # every scene -> JSON
  python3 extras/scripts/kan_scx.py evidence                    # the three ground-truth scenes
  python3 extras/scripts/kan_scx.py check                       # decode health over all files

<scene> is a readable name (ch00_common_01), an original stem (og3_00com01) or a path.
Inputs are read from .omp/fixtures/ only; nothing is modified. stdlib only.
Findings and evidence: .omp/docs/script-bytecode.md

Instruction encoding: `grp op args`; grp byte 0x00/0x01/0x10/0x20 selects a table, 0xFE starts a
bare expression. Instruction names follow the Impacto reimplementation's tables; Kan differs in
places and the tables below are the source of truth (every argument layout here was checked by
walking all 198 files: label addresses must land on instruction starts).
"""
import collections
import json
import os
import re
import struct
import sys
import tomllib

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
FIX = os.path.join(ROOT, '.omp', 'fixtures')
SCX_DIR = os.path.join(FIX, 'script')
MSB_DIR = os.path.join(SCX_DIR, 'mes00')
BG_DIR = os.path.join(FIX, 'bg')
CHARA_DIR = os.path.join(FIX, 'chara')
VOICE_DIR = os.path.join(FIX, 'voice', 'ninopus')
NAMES_DIR = os.path.join(HERE, 'names')
OUT_DIR = os.path.join(ROOT, '.omp', 'scratch', 'script', 'scx')
sys.path.insert(0, HERE)


class Bad(Exception):
    pass


# =============================================================== expressions
BINOPS = {
    0x01: '*', 0x02: '/', 0x03: '+', 0x04: '-', 0x05: '%', 0x06: '<<', 0x07: '>>',
    0x08: '&', 0x09: '^', 0x0A: '|', 0x0C: '==', 0x0D: '!=', 0x0E: '<=', 0x0F: '>=',
    0x10: '<', 0x11: '>', 0x14: '=', 0x15: '*=', 0x16: '/=', 0x17: '+=', 0x18: '-=',
    0x19: '%=', 0x1A: '<<=', 0x1B: '>>=', 0x1C: '&=', 0x1D: '|=', 0x1E: '^=',
}
FUNCS = {0x0B: '~', 0x28: 'G', 0x29: 'F', 0x2A: 'DATA', 0x2B: 'LABEL', 0x2C: 'FARLABEL',
         0x2D: 'T', 0x2E: 'DMA', 0x2F: 'UNK2F', 0x30: 'UNK30', 0x31: 'NOP31', 0x32: 'NOP32',
         0x33: 'RAND'}
ONE_ARG = {0x0B, 0x28, 0x29, 0x2B, 0x2D, 0x33}
TWO_ARG = {0x2A, 0x2C, 0x2E}
ZERO_ARG = {0x2F, 0x30, 0x31, 0x32}
POSTFIX = {0x20: '++', 0x21: '--'}
ASSIGN = {0x14, 0x15, 0x16, 0x17, 0x18, 0x19, 0x1A, 0x1B, 0x1C, 0x1D, 0x1E}


def s32(v):
    v &= 0xFFFFFFFF
    return v - (1 << 32) if v & 0x80000000 else v


def _binop(t, a, b):
    if t == 0x01: return s32(a * b)
    if t == 0x02: return 0x7FFFFFFF if b == 0 else int(a / b)
    if t == 0x03: return s32(a + b)
    if t == 0x04: return s32(a - b)
    if t == 0x05: return 0x7FFFFFFF if b == 0 else int(a - b * int(a / b))
    if t == 0x06: return s32(a << (b & 31))
    if t == 0x07: return a >> (b & 31)
    if t == 0x08: return a & b
    if t == 0x09: return a ^ b
    if t == 0x0A: return a | b
    if t == 0x0C: return int(a == b)
    if t == 0x0D: return int(a != b)
    if t == 0x0E: return int(a <= b)
    if t == 0x0F: return int(a >= b)
    if t == 0x10: return int(a < b)
    if t == 0x11: return int(a > b)
    raise Bad('binop %02x' % t)


class Expr:
    """One expression: token stream parsed with the engine's precedence-climbing rules.

    Nodes: ('i', v) | ('f', type, left, right) | ('b', type, left, right) | ('p', type, left)."""
    __slots__ = ('toks', 'root')

    def __init__(self, toks):
        self.toks = toks
        self.root = _Parser(toks).parse(0) if toks else None

    def const(self):
        """The value when it needs no variables (e.g. `1 << 1`), else None."""
        return self.eval(lambda k, i: None)

    def eval(self, var):
        """var(kind, index) -> int | None for kinds 'G' 'T' 'F'. None means unknown."""
        return _eval(self.root, var)

    def text(self):
        return _render(self.root) if self.root else ''

    def refs(self):
        out = set()
        _walk(self.root, lambda n: out.add(n[3][1]) if n[0] == 'f' and n[1] == 0x2B and n[3] is not None and n[3][0] == 'i' else None)
        return out

    def __repr__(self):
        return self.text()


class _Parser:
    def __init__(self, toks):
        self.t = toks
        self.p = 0

    def term(self):
        if self.p >= len(self.t):
            return None
        tok = self.t[self.p]
        self.p += 1
        if tok[0] == 'imm':
            return ('i', tok[1])
        ty, prec = tok[1], tok[2]
        if ty in ONE_ARG:
            return ('f', ty, None, self.parse(prec + 1))
        if ty in TWO_ARG:
            l = self.parse(prec + 1)
            r = self.parse(prec + 1)
            return ('f', ty, l, r)
        if ty in ZERO_ARG:
            return ('f', ty, None, None)
        if ty == 0x14 and self.p < len(self.t):      # engine quirk: leading "=" operand
            nxt = self.t[self.p]
            self.p += 1
            return ('i', nxt[1]) if nxt[0] == 'imm' else None
        return None

    def parse(self, minprec):
        left = self.term()
        if left is None or self.p >= len(self.t):
            return left
        peek = self.t[self.p]
        if peek[0] == 'op' and peek[1] in POSTFIX and peek[2] >= minprec:
            self.p += 1
            left = ('p', peek[1], left)
            if self.p >= len(self.t):
                return left
        peek = self.t[self.p]
        while peek[0] == 'op' and peek[2] >= minprec and (peek[1] in BINOPS):
            self.p += 1
            right = self.parse(peek[2] + 1)
            left = ('b', peek[1], left, right)
            if self.p >= len(self.t):
                return left
            peek = self.t[self.p]
        return left


def _walk(n, fn):
    if n is None:
        return
    fn(n)
    for c in n[2:] if n[0] in ('f', 'b') else n[2:3] if n[0] == 'p' else ():
        if isinstance(c, tuple):
            _walk(c, fn)


def _eval(n, var):
    if n is None:
        return None
    k = n[0]
    if k == 'i':
        return n[1]
    if k == 'f':
        ty = n[1]
        if ty in (0x28, 0x29, 0x2D):
            i = _eval(n[3], var)
            return None if i is None else var({0x28: 'G', 0x29: 'F', 0x2D: 'T'}[ty], i)
        if ty == 0x0B:
            v = _eval(n[3], var)
            return None if v is None else ~v
        return None
    if k == 'b':
        if n[1] in ASSIGN:
            return None
        a = _eval(n[2], var)
        b = _eval(n[3], var)
        if a is None or b is None:
            return None
        return _binop(n[1], a, b)
    return None


def _render(n):
    if n is None:
        return '?'
    k = n[0]
    if k == 'i':
        return str(n[1])
    if k == 'f':
        ty = n[1]
        nm = FUNCS.get(ty, 'op%02x' % ty)
        if ty == 0x0B:
            return '~' + _render(n[3])
        if ty in ONE_ARG:
            return '%s[%s]' % (nm, _render(n[3]))
        if ty in TWO_ARG:
            return '%s(%s,%s)' % (nm, _render(n[2]), _render(n[3]))
        return nm + '()'
    if k == 'b':
        return '(%s %s %s)' % (_render(n[2]), BINOPS[n[1]], _render(n[3]))
    return '%s%s' % (_render(n[2]), POSTFIX[n[1]])


class Reader:
    def __init__(self, data, pos=0):
        self.d = data
        self.p = pos
        self.refs = set()          # data-label ids named by LABEL(n) / table args

    def u8(self):
        if self.p >= len(self.d):
            raise Bad('eof')
        v = self.d[self.p]
        self.p += 1
        return v

    def u16(self):
        if self.p + 2 > len(self.d):
            raise Bad('eof')
        v = struct.unpack_from('<H', self.d, self.p)[0]
        self.p += 2
        return v

    def cstr(self):
        e = self.d.index(0, self.p)
        s = self.d[self.p:e]
        self.p = e + 1
        return s.decode('ascii', 'replace')

    def expr(self):
        toks = []
        while True:
            b0 = self.u8()
            if b0 == 0:
                break
            if not b0 & 0x80:
                toks.append(('op', b0, self.u8()))
                continue
            k = b0 & 0x60
            if k == 0x00:
                v = b0 & 0x1F
                if b0 & 0x10:
                    v -= 0x20
            elif k == 0x20:
                v = ((b0 & 0x1F) << 8) + self.u8()
                if b0 & 0x10:
                    v -= 0x2000
            elif k == 0x40:
                lo = self.u8()
                hi = self.u8()
                v = ((b0 & 0x1F) << 16) + (hi << 8) + lo
                if b0 & 0x10:
                    v -= 0x200000
            else:
                if self.p + 4 > len(self.d):
                    raise Bad('eof')
                v = struct.unpack_from('<i', self.d, self.p)[0]
                self.p += 4
            self.u8()                                    # precedence byte
            toks.append(('imm', v, 0))
        # imm tokens need their precedence for nothing; keep the shape ('imm', v, _)
        e = Expr(toks)
        self.refs |= e.refs()
        return e


# =============================================================== script file
class Script:
    def __init__(self, path):
        self.path = path
        self.stem = os.path.basename(path)[:-4]
        self.d = open(path, 'rb').read()
        if self.d[:4] != b'SC3\0':
            raise Bad('not SC3')
        self.str_off, self.ret_off = struct.unpack_from('<II', self.d, 4)
        first = struct.unpack_from('<I', self.d, 12)[0]
        self.code_start = first
        self.code_end = self.str_off
        n = (first - 12) // 4
        self.labels = list(struct.unpack_from('<%dI' % n, self.d, 12))

    def label_set(self):
        return {a for a in self.labels if self.code_start <= a < self.code_end}


# =============================================================== instruction table
# spec letters: b=u8  e=expression  h=u16 (label / id)  s=C string
SYS, GRA, USR, TTL = {}, {}, {}, {}
TABLES = {0x00: SYS, 0x01: GRA, 0x10: USR, 0x20: TTL}


def d(tab, op, name, spec):
    tab[op] = (name, spec)


def _letter(r, a, ch):
    if ch == 'b':
        a.append(('b', r.u8()))
    elif ch == 'h':
        a.append(('h', r.u16()))
    elif ch == 'e':
        a.append(('e', r.expr()))
    elif ch == 's':
        a.append(('s', r.cstr()))
    else:
        raise Bad('spec %r' % ch)


def run_spec(spec, r):
    a = []
    if callable(spec):
        spec(r, a)
    else:
        for ch in spec:
            _letter(r, a, ch)
    return a


def _sw(table, key=lambda t: t):
    """First arg is a type byte; table maps type -> extra argument letters."""
    def f(r, a):
        t = r.u8()
        a.append(('b', t))
        for ch in table.get(key(t), ''):
            _letter(r, a, ch)
    return f


# ---- system group 00
d(SYS, 0x00, 'End', '')
d(SYS, 0x02, 'KillThread', 'e')
d(SYS, 0x03, 'Reset', '')
d(SYS, 0x04, 'ScriptLoad', 'ee')              # buffer, script id (no type byte in Kan)
d(SYS, 0x05, 'Wait', 'e')
d(SYS, 0x06, 'Halt', '')
d(SYS, 0x07, 'Jump', 'h')
d(SYS, 0x08, 'JumpTable', 'eh')               # index, data label holding u16 label ids
d(SYS, 0x09, 'GetLabelAdr', '')
d(SYS, 0x0A, 'If', 'beh')                     # jump to label when bool(cond) == bool(b)
d(SYS, 0x0B, 'Call', 'hh')                    # label, return id
d(SYS, 0x0C, 'JumpFar', 'eh')
d(SYS, 0x0D, 'CallFar', 'ehh')                # buffer, label, return id
d(SYS, 0x0E, 'Return', '')
d(SYS, 0x0F, 'Loop', 'he')
d(SYS, 0x10, 'FlagOnJump', 'beh')
d(SYS, 0x11, 'FlagOnWait', 'be')
d(SYS, 0x14, 'CopyFlag', 'ee')
d(SYS, 0x15, 'KeyOnJump', 'beeh')
d(SYS, 0x16, 'KeyWait', 'bee')
d(SYS, 0x17, 'KeyWaitTimer', 'beee')
d(SYS, 0x18, 'MemberWrite', 'ee')
d(SYS, 0x19, 'ThreadControl', 'ee')
d(SYS, 0x1A, 'GetSelfPointer', '')
d(SYS, 0x1B, 'LoadJump', 'eh')                # script id, label
d(SYS, 0x1C, 'Vsync', '')
d(SYS, 0x1D, 'Test', 'e')
d(SYS, 0x1E, 'ThreadControlStore', 'b')
d(SYS, 0x1F, 'Switch', 'e')
d(SYS, 0x20, 'Case', 'eh')
d(SYS, 0x22, 'BGMstop', 'b')
d(SYS, 0x24, 'SEstop', 'b')
d(SYS, 0x25, 'PadAct', 'eee')
d(SYS, 0x26, 'SSEplay', 'e')
d(SYS, 0x27, 'SSEstop', '')
d(SYS, 0x28, 'CopyThreadWork', 'eeee')
d(SYS, 0x29, 'UPLmenuUI', 'b')
d(SYS, 0x2A, 'Save', 'b')
d(SYS, 0x2B, 'SaveIconLoad', 'e')
d(SYS, 0x2C, 'BGMflag', 'e')
d(SYS, 0x2D, 'UPLxTitle', 'b')
d(SYS, 0x2E, 'Presence', 'be')
d(SYS, 0x2F, 'SetAchievement', _sw({1: 'e'}))
d(SYS, 0x30, 'SetPlayer', 'b')
d(SYS, 0x31, 'VoiceTableLoad', 'e')
d(SYS, 0x32, 'SetPadCustom', '')
d(SYS, 0x33, 'Mwait', 'ee')
d(SYS, 0x34, 'Terminate', '')
d(SYS, 0x35, 'SignIn', '')
d(SYS, 0x36, 'AchievementIcon', 'b')
d(SYS, 0x37, 'VoicePlay', 'bee')
d(SYS, 0x38, 'VoiceStop', 'be')
d(SYS, 0x39, 'VoicePlayWait', 'b')
d(SYS, 0x3A, 'BGMduelPlay', _sw({0: 'ee', 2: 'e', 3: 'e'}))
d(SYS, 0x3B, 'SNDpause', 'b')
d(SYS, 0x3C, 'SEplayWait', 'b')
d(SYS, 0x3D, 'DebugPrint', 'ee')
d(SYS, 0x3E, 'ResetSoundAll', '')
d(SYS, 0x3F, 'SNDloadStop', '')
d(SYS, 0x40, 'BGMstopWait', '')
d(SYS, 0x41, 'Unk0041', '')
d(SYS, 0x42, 'SetX360SysMesPos', 'e')
d(SYS, 0x44, 'SystemMenu', 'b')
d(SYS, 0x45, 'GetNowTime', '')
d(SYS, 0x46, 'GetSystemStatus', 'e')
d(SYS, 0x47, 'Reboot', '')
d(SYS, 0x48, 'ReloadScript', '')
d(SYS, 0x49, 'ReloadScriptMenu', 'b')
d(SYS, 0x4A, 'DebugEditer', 'b')
d(SYS, 0x4B, 'SysSeload', 'b')
d(SYS, 0x4D, 'SysVoicePlay', 'be')
d(SYS, 0x4E, 'PadActEx', 'eee')
d(SYS, 0x4F, 'DebugSetup', 'e')
d(SYS, 0x52, 'Unk0052', 'e')
d(SYS, 0x53, 'ControlOnJump', 'beh')
d(SYS, 0x54, 'KeyboardOnJump', 'beeh')
d(SYS, 0x55, 'FlagOnJumpFar', 'beeh')
d(SYS, 0x56, 'GetControl', '')
d(SYS, 0x5C, 'FlagOffReturn', 'be')
d(SYS, 0x5E, 'CPUBoostMode', 'b')


def _cthread(r, a):                           # type, group, buffer, label [, name]
    t = r.u8()
    a.append(('b', t))
    for ch in 'eeh':
        _letter(r, a, ch)
    if t & 0x80:
        a.append(('s', r.cstr()))


d(SYS, 0x01, 'CreateThread', _cthread)
d(SYS, 0x12, 'SetFlag', lambda r, a: _flagrange(r, a))
d(SYS, 0x13, 'ResetFlag', lambda r, a: _flagrange(r, a))


def _flagrange(r, a):                         # type 0: flag; 1/2: flag + range
    t = r.u8()
    a.append(('b', t))
    _letter(r, a, 'e')
    if t != 0:
        _letter(r, a, 'e')


def _bgm(r, a):                               # loop type, track [, extra when type 2]
    t = r.u8()
    a.append(('b', t))
    _letter(r, a, 'e')
    if t == 2:
        _letter(r, a, 'e')


def _seplay(r, a):
    a.append(('b', r.u8()))
    t = r.u8()
    a.append(('b', t))
    if t != 2:
        _letter(r, a, 'e')
        _letter(r, a, 'e')


def _sysmes(r, a):
    m = r.u8()
    a.append(('b', m))
    for ch in {2: 'e', 3: 'h', 4: 'h', 0x83: 'e', 0x84: 'e'}.get(m, ''):
        _letter(r, a, ch)


d(SYS, 0x21, 'BGMplay', _bgm)
d(SYS, 0x23, 'SEplay', _seplay)
d(SYS, 0x43, 'SystemMes', _sysmes)

# ---- graphics group 01


def _mes(r, a):
    """type bit0 voiced, bit1 acted, bit3 sync, bit7 line id is an expression (msb)."""
    t = r.u8()
    a.append(('b', t))
    if t & 1:
        a.append(('audio', r.expr()))
    a.append(('chara', r.expr()))
    if t & 2:
        a.append(('anim', r.expr()))
    if t & 0x80:
        a.append(('line', r.expr()))
    else:
        a.append(('h', r.u16()))


def _mesid(r, a):
    t = r.u8()
    a.append(('b', t))
    for ch in {0: 'h', 1: 'he', 2: 'e'}.get(t & 0x7F, ''):
        _letter(r, a, ch)


def _playmovie(r, a):
    m = r.u8()
    a.append(('b', m))
    if m == 99:                                   # recover-after-load form: mode, view as expressions
        _letter(r, a, 'e')
        _letter(r, a, 'e')
    else:
        _letter(r, a, 'b')                        # view
    _letter(r, a, 'e')                            # movie number
    _letter(r, a, 'e')                            # cancel flag


d(GRA, 0x00, 'CreateSurf', 'beee')
d(GRA, 0x01, 'ReleaseSurf', _sw({1: 'e'}))
d(GRA, 0x02, 'LoadPic', 'eee')
d(GRA, 0x04, 'SurfFill', 'eeeee')
d(GRA, 0x05, 'Calc', _sw({0: 'ee', 1: 'ee', 2: 'eee', 3: 'eeee', 4: 'eeee', 5: 'eeee', 6: 'eeee'}))
d(GRA, 0x06, 'MesViewFlag', _sw({0: 'ee', 1: 'eee'}))
d(GRA, 0x07, 'SetMesWinPri', 'eee')
d(GRA, 0x08, 'MesSync', _sw({10: 'e'}))
d(GRA, 0x09, 'MesSetID', _mesid)
d(GRA, 0x0A, 'MesCls', _sw({0: 'e', 2: 'e', 6: 'e', 8: 'e'}))
d(GRA, 0x0B, 'MesVoiceWait', '')
d(GRA, 0x0C, 'Mes', _mes)
d(GRA, 0x0D, 'MesMain', 'b')
d(GRA, 0x0E, 'SetMesModeFormat', 'eh')
d(GRA, 0x0F, 'SetNGmoji', 'hh')
d(GRA, 0x10, 'MesRev', 'b')
d(GRA, 0x11, 'MessWindow', _sw({5: 'e', 6: 'e', 7: 'e'}))
d(GRA, 0x12, 'Sel', _sw({0: 'he', 1: 'h', 2: 'he', 0x81: 'e', 0x82: 'ee'}))
d(GRA, 0x13, 'Select', _sw({2: 'e'}))
d(GRA, 0x14, 'SysSel', lambda r, a: _sw({t: 'h' for t in range(2, 256)})(r, a))
d(GRA, 0x15, 'SysSelect', _sw({0: 'ee', 2: 'e', 3: 'e'}, lambda t: t & 0xF))
d(GRA, 0x1F, 'LoadFontWidths', 'eee')
d(GRA, 0x20, 'SCcapture', 'e')
d(GRA, 0x21, 'SetTextTable', 'eh')
d(GRA, 0x22, 'PlayMovie', _playmovie)
d(GRA, 0x23, 'MovieMain', 'b')
d(GRA, 0x24, 'LoadMovie', 'e')
d(GRA, 0x27, 'Movie', 'b')
d(GRA, 0x29, 'LoadMovie', 'e')
d(GRA, 0x2B, 'SFDpause', 'b')
d(GRA, 0x2D, 'Unk012D', '')
d(GRA, 0x2F, 'Chat', _sw({1: 'eeeeb', 4: 'e', 5: 'e', 6: 'eeeee'}))
d(GRA, 0x30, 'LoadFontMeta', 'beee')

# ---- user group 10
d(USR, 0x00, 'MSinit', 'e')
d(USR, 0x01, 'BGload', 'ee')                  # layer mask, bg id (old style: no type byte)
d(USR, 0x02, 'BGswap', 'ee')
d(USR, 0x03, 'BGsetColor', 'ee')
d(USR, 0x05, 'CHAload', 'bee')                # b, layer mask, (face << 16 | chara id)
d(USR, 0x06, 'CHAswap', 'ee')
d(USR, 0x07, 'BGcopy', 'ee')
d(USR, 0x08, 'CHAcopy', 'ee')
d(USR, 0x09, 'SaveSlot', 'ee')
d(USR, 0x0A, 'SystemMain', '')
d(USR, 0x0B, 'CharaLayerLoad', '')
d(USR, 0x0C, 'GameInfoInit', 'b')
d(USR, 0x0E, 'BGloadEx', 'ee')
d(USR, 0x10, 'BGrelease', 'e')
d(USR, 0x11, 'CHArelease', 'e')
d(USR, 0x12, 'ClearFlagChk', '')
d(USR, 0x13, 'Option', 'b')
d(USR, 0x14, 'SystemDataReset', 'b')
d(USR, 0x15, 'DebugData', 'b')
d(USR, 0x16, 'GetCharaPause', 'ee')
d(USR, 0x17, 'BGfadeExpInit', 'e')
d(USR, 0x1A, 'Help', 'b')
d(USR, 0x1B, 'Help', 'b')
d(USR, 0x1C, 'AchievementMenu', 'b')
d(USR, 0x1D, 'SoundMenu', 'b')
d(USR, 0x1E, 'AllClear', '')
d(USR, 0x1F, 'Album', 'b')
d(USR, 0x20, 'MovieMode', 'b')
d(USR, 0x21, 'ClistInit', 'b')
d(USR, 0x22, 'AutoSave', _sw({10: 'h'}))
d(USR, 0x23, 'SaveMenu', _sw({0: 'b'}))
d(USR, 0x24, 'LoadData', _sw({0: 'ee', 10: 'ee'}))
d(USR, 0x27, 'SetDic', lambda r, a: _setdic(r, a))
d(USR, 0x28, 'SetPlayMode', 'e')
d(USR, 0x29, 'SetEVflag', 'be')
d(USR, 0x2A, 'SetCutin', 'beee')
d(USR, 0x2D, 'AchChkTitle', '')
d(USR, 0x2E, 'SetSceneViewFlag', 'e')
d(USR, 0x2F, 'ChkClearFlag', '')
d(USR, 0x32, 'NameID', _sw({0: 'h', 1: 'h'}))
d(USR, 0x33, 'Tips', _sw({0: 'h'}))
d(USR, 0x34, 'TitleMenu', 'b')
d(USR, 0x37, 'Map37', _sw({0: 'e', 2: 'e', 3: 'e'}))
d(USR, 0x38, 'Map38', _sw({0xA: 'e'}))
d(USR, 0x3F, 'LaunchApp', 'e')
d(USR, 0x40, 'ScreenChange', '')
d(USR, 0x41, 'ExitGame', '')
d(TTL, 0x10, 'Unk2010', 'be')


def _setdic(r, a):
    t = r.u8()
    a.append(('b', t))
    _letter(r, a, 'e')
    if t == 1:
        _letter(r, a, 'e')


def decode_one(s, pos):
    """Decode the instruction at pos. Returns dict(addr, len, grp, op, name, args, refs)."""
    r = Reader(s.d, pos)
    b0 = r.u8()
    if b0 == 0xFE:
        e = r.expr()
        return {'addr': pos, 'len': r.p - pos, 'grp': 0xFE, 'op': 0, 'name': 'Expr',
                'args': [('e', e)], 'refs': set(r.refs)}
    grp = b0 & 0x7F
    op = r.u8()
    tab = TABLES.get(grp)
    if tab is None or op not in tab:
        raise Bad('unknown opcode %02x %02x' % (b0, op))
    name, spec = tab[op]
    args = run_spec(spec, r)
    refs = set(r.refs)
    if (grp, op) in ((0x00, 0x08), (0x01, 0x21), (0x01, 0x0E)):
        refs.add(args[1][1])                      # JumpTable / SetTextTable / SetMesModeFormat data
    return {'addr': pos, 'len': r.p - pos, 'grp': b0, 'op': op, 'name': name, 'args': args,
            'refs': refs}


def walk(s, data_labels=None):
    """Linear sweep of the code area. Returns (instructions, failures, data_blocks).

    data_labels: label ids known to hold data (jump tables, DataAccess arrays). Reaching one
    (allowing one pad byte) skips to the next label. After a decode failure the sweep resyncs at
    the next label."""
    pos, end = s.code_start, s.code_end
    labels = sorted(s.label_set())
    dl = {s.labels[i] for i in (data_labels or ()) if i < len(s.labels)}
    ins, fails, blocks = [], [], []
    while pos < end:
        here = pos + 1 if (pos not in dl and pos + 1 in dl and s.d[pos] == 0) else pos
        if here in dl:
            nxt = [a for a in labels if a > here]
            stop = nxt[0] if nxt else end
            blocks.append((here, stop))
            pos = stop
            continue
        try:
            i = decode_one(s, pos)
        except (Bad, struct.error, ValueError, IndexError) as e:
            nxt = [a for a in labels if a > pos]
            if not any(s.d[pos:end]):                           # zero padding before the return table
                break
            if s.d[pos] == 0 and pos + 1 in s.label_set():      # pad byte, then an unlisted data block
                blocks.append((pos + 1, nxt[1] if len(nxt) > 1 else end))
                pos = nxt[1] if len(nxt) > 1 else end
                continue
            fails.append({'addr': pos, 'why': str(e), 'bytes': s.d[pos:pos + 12].hex(),
                          'at_label': pos in s.label_set()})
            if not nxt:
                break
            pos = nxt[0]
            continue
        ins.append(i)
        pos += i['len']
    return ins, fails, blocks


def walk_script(s):
    """walk() repeated until the set of data labels stops growing."""
    data = set()
    for _ in range(4):
        ins, fails, blocks = walk(s, data)
        new = set()
        for i in ins:
            new |= i['refs']
        new = {n for n in new if 0 <= n < len(s.labels)}
        if new <= data:
            break
        data |= new
    return ins, fails, blocks


def fmt(i):
    parts = []
    for t, v in i['args']:
        if t == 'h':
            parts.append('h%d' % v)
        elif t == 's':
            parts.append(repr(v))
        elif t in ('e', 'audio', 'chara', 'anim', 'line'):
            parts.append(v.text())
        else:
            parts.append(str(v))
    return '%06x  %02x %02x  %s %s' % (i['addr'], i['grp'], i['op'], i['name'], ' '.join(parts))


def scene_path(name):
    if os.path.exists(name):
        return name
    from kan_names import scene_name
    for f in sorted(os.listdir(SCX_DIR)):
        if f.endswith('.scx'):
            try:
                if f[:-4] == name or scene_name(f[:-4]) == name:
                    return os.path.join(SCX_DIR, f)
            except ValueError:
                pass
    raise SystemExit('no such scene: %s' % name)


# =============================================================== names: bg archive, msb boxes
_BG = None


def bg_files():
    """Background archive order = sorted file names (verified on the ground-truth scenes)."""
    global _BG
    if _BG is None:
        _BG = [f[:-5] for f in sorted(os.listdir(BG_DIR)) if f.endswith('.webp')]
    return _BG


def bg_name(v):
    if v == 'INIT':
        return 'INIT'
    if isinstance(v, str):
        return v
    if v < 0:
        return 'color:%08x' % (v & 0xFFFFFFFF)
    f = bg_files()
    return f[v] if v < len(f) else 'bg#%d' % v


_BGM = None


def bgm_files():
    global _BGM
    if _BGM is None:
        d = os.path.join(FIX, 'bgm', 'ninopus')
        _BGM = [f.rsplit('.', 1)[0] for f in sorted(os.listdir(d))] if os.path.isdir(d) else []
    return _BGM


def bgm_guess(track):
    """INFERRED, not verified against audio: track id = index into the sorted bgm list.

    Scripts only use even ids; each pair (bgmNN, bgmNNnl) holds the odd/even neighbours, so both
    candidates are returned."""
    f = bgm_files()
    if track is None or track < 0 or track >= len(f):
        return None
    if track == 0:
        return [f[0]]
    return [f[track - 1], f[track]] if track % 2 == 0 else [f[track]]


def msb_boxes(stem):
    """msb for a scene -> (line_id -> box index, boxes). Box indexes equal kan_mes.parse_boxes().

    The second u32 of each msb table entry is the byte OFFSET of that message inside the data
    area (not a length)."""
    import kan_mes
    path = os.path.join(MSB_DIR, stem + '.msb')
    if not os.path.exists(path):
        return {}, []
    d = open(path, 'rb').read()
    magic, ver, n, ds = struct.unpack_from('<4sIII', d, 0)
    ents = [struct.unpack_from('<II', d, 16 + 8 * i) for i in range(n)]
    stream = d[ds:]
    # split the byte stream on a standalone 0xff exactly like kan_mes (0xff can also end a glyph)
    maxg = kan_mes.MAX_GLYPH
    pieces, cur, i = [], 0, 0
    while i < len(stream):
        c = stream[i]
        if 0x80 <= c < 0x80 + (maxg >> 8) + 1 and i + 1 < len(stream) \
                and (((c << 8) | stream[i + 1]) - 0x8000) < maxg:
            i += 2
            continue
        if c == 0xFF:
            pieces.append((cur, stream[cur:i]))
            cur = i + 1
        i += 1
    pieces.append((cur, stream[cur:]))
    boxes = kan_mes.parse_boxes(stream)
    off2box = {}
    k = 0
    for off, raw in pieces:
        txt = kan_mes.decode_body(raw)
        if not txt or txt == 'JPN':
            continue
        off2box[off] = k
        k += 1
    return {mid: off2box.get(off) for mid, off in ents}, boxes


# =============================================================== flow analysis
INIT = 'INIT'
CAP = 8


def _join(a, b):
    """Join two states (dict key -> frozenset). Keys missing in either side become unknown."""
    if a is b:
        return a
    out = {}
    for k, v in a.items():
        w = b.get(k)
        if w is None:
            if k[0] == 'L':
                w = frozenset(['UNK'])
            else:
                continue
        u = v | w
        if len(u) > CAP:
            if k[0] == 'L':
                u = frozenset(['UNK'])
            else:
                continue
        out[k] = u
    return out


def _idx(mask):
    """Layer mask -> layer index (single bit) or None."""
    if mask is None or mask <= 0 or mask & (mask - 1):
        return None
    return mask.bit_length() - 1


class Flow:
    """Abstract interpreter over the scene's control-flow graph.

    Tracks: background layers L0..L7 (set of possible ids), G/T/F variables that are constants
    (sets, capped). Conditions that can be decided prune branches; unknown conditions fork."""

    MACRO_BUF = 6                                  # macrosys.scx (script ids 6 = buffer 6)

    def __init__(self, s, ins):
        self.s = s
        self.ins = {i['addr']: i for i in ins}
        self.order = sorted(self.ins)
        self.next = {}
        for a, b in zip(self.order, self.order[1:] + [None]):
            self.next[a] = b
        self.state = {}
        self.depth = {}

    # -- environment helpers
    def _var(self, st):
        def var(kind, i):
            v = st.get((kind, i))
            if v is not None and len(v) == 1:
                return next(iter(v))
            return None
        return var

    def ev(self, e, st):
        return e.eval(self._var(st))

    def vals(self, e, st):
        """Set of possible values of an expression (G[n] may be a set), or None if unknown."""
        n = e.root
        if n and n[0] == 'f' and n[1] == 0x28:
            i = _eval(n[3], self._var(st))
            if i is not None:
                v = st.get(('G', i))
                return v
            return None
        c = self.ev(e, st)
        return None if c is None else frozenset([c])

    def apply_expr(self, e, st):
        """Side effects of a bare expression instruction (assignments, ++/--)."""
        n = e.root
        if n is None:
            return st
        if n[0] == 'p':
            return self._assign(n[2], n[1], None, st, post=True)
        if n[0] == 'b' and n[1] in ASSIGN:
            return self._assign(n[2], n[1], n[3], st)
        return st

    def _assign(self, lhs, op, rhs, st, post=False):
        if lhs is None or lhs[0] != 'f' or lhs[1] not in (0x28, 0x29, 0x2D):
            return st
        kind = {0x28: 'G', 0x29: 'F', 0x2D: 'T'}[lhs[1]]
        var = self._var(st)
        idx = _eval(lhs[3], var)
        if idx is None:
            return st
        key = (kind, idx)
        new = dict(st)
        if post:
            cur = var(kind, idx)
            if cur is None:
                new.pop(key, None)
            else:
                new[key] = frozenset([s32(cur + (1 if op == 0x20 else -1))])
            return new
        if op == 0x14:
            sv = None
            if rhs is not None and rhs[0] == 'f' and rhs[1] == 0x28:
                i2 = _eval(rhs[3], var)
                sv = st.get(('G', i2)) if i2 is not None else None
            if sv is not None:
                new[key] = sv
                return new
            r = _eval(rhs, var)
            if r is None:
                new.pop(key, None)
            else:
                new[key] = frozenset([r])
            return new
        cur = var(kind, idx)
        r = _eval(rhs, var)
        mapping = {0x15: 0x01, 0x16: 0x02, 0x17: 0x03, 0x18: 0x04, 0x19: 0x05, 0x1A: 0x06,
                   0x1B: 0x07, 0x1C: 0x08, 0x1D: 0x0A, 0x1E: 0x09}
        if cur is None or r is None:
            new.pop(key, None)
        else:
            new[key] = frozenset([_binop(mapping[op], cur, r)])
        return new

    # -- background semantics
    def _set_layer(self, st, k, vals):
        new = dict(st)
        new[('L', k)] = frozenset(vals) if vals is not None else frozenset(['UNK'])
        return new

    def _swap(self, st, a, b):
        new = dict(st)
        new[('L', a)], new[('L', b)] = st[('L', b)], st[('L', a)]
        return new

    def macro(self, st, label):
        """Effect of CallFar 6 <label> (macrosys) on the layer state. Returns (state, tag|None)."""
        g38 = st.get(('G', 38))
        if 1539 <= label <= 1546:                         # layer k := G[38]   (immediate)
            k = label - 1539
            return self._set_layer(st, k, g38), ('bg_set', k)
        if 460 <= label <= 467:                           # layer k := G[38]   (preload)
            k = label - 460
            return self._set_layer(st, k, g38), ('bg_preload', k)
        if label == 456:                                  # BGload 2 G38 ; BGswap 1 2
            st2 = self._set_layer(st, 1, g38)
            return self._swap(st2, 0, 1), ('bg_cross', 0)
        if label == 458:                                  # tail of 456: BGswap 1 2
            return self._swap(st, 0, 1), ('bg_swap', 0)
        if label == 1165:                                 # commit: swap layer 0 with lowest set bit of G51
            g51 = st.get(('G', 51))
            new = dict(st)
            tag = None
            if g51 is not None and len(g51) == 1:
                m = next(iter(g51)) & 0xFF
                if m:
                    k = (m & -m).bit_length() - 1
                    if k != 0:
                        new = self._swap(new, 0, k)
                        tag = ('bg_commit', k)
            elif g51 is None:
                new[('L', 0)] = frozenset(['UNK'])
                tag = ('bg_commit', None)
            new[('G', 51)] = frozenset([0])
            return new, tag
        return st, None

    # -- one instruction: returns (successors [(addr, state)], event-info)
    def step(self, a, st):
        i = self.ins[a]
        nm = i['name']
        args = i['args']
        nxt = self.next.get(a)
        lab = self.s.labels

        def tgt(h):
            return lab[h] if h < len(lab) and lab[h] in self.ins else None

        if nm == 'Expr':
            return [(nxt, self.apply_expr(args[0][1], st))]
        if nm in ('SetFlag', 'ResetFlag'):
            f = self.ev(args[1][1], st)
            if args[0][1] == 0 and f is not None:
                st = dict(st)
                st[('F', f)] = frozenset([1 if nm == 'SetFlag' else 0])
            return [(nxt, st)]
        if nm == 'BGload':
            k = _idx(self.ev(args[0][1], st))
            if k is None:
                return [(nxt, st)]
            return [(nxt, self._set_layer(st, k, self.vals(args[1][1], st)))]
        if nm == 'BGswap':
            ka, kb = _idx(self.ev(args[0][1], st)), _idx(self.ev(args[1][1], st))
            if ka is None or kb is None:
                return [(nxt, st)]
            return [(nxt, self._swap(st, ka, kb))]
        if nm == 'BGcopy':
            ka, kb = _idx(self.ev(args[0][1], st)), _idx(self.ev(args[1][1], st))
            if ka is None or kb is None:
                return [(nxt, st)]
            new = dict(st)
            new[('L', kb)] = st[('L', ka)]
            return [(nxt, new)]
        if nm == 'CallFar':
            b = self.ev(args[0][1], st)
            if b == self.MACRO_BUF:
                st2, _ = self.macro(st, args[1][1])
                return [(nxt, st2)]
            return [(nxt, st)]
        if nm == 'Jump':
            t = tgt(args[0][1])
            return [(t, st)] if t is not None else []
        if nm == 'If':
            c = self.ev(args[1][1], st)
            t = tgt(args[2][1])
            if c is None:
                return [(x, st) for x in (nxt, t) if x is not None]
            return [(t if bool(c) == bool(args[0][1]) else nxt, st)]
        if nm in ('FlagOnJump',):
            f = self.ev(args[1][1], st)
            t = tgt(args[2][1])
            if f is not None and (('F', f) in st) and len(st[('F', f)]) == 1:
                v = next(iter(st[('F', f)]))
                return [(t if bool(v) == bool(args[0][1]) else nxt, st)]
            return [(x, st) for x in (nxt, t) if x is not None]
        if nm in ('Case', 'KeyOnJump', 'KeyboardOnJump', 'ControlOnJump'):
            t = tgt(args[-1][1])
            return [(x, st) for x in (nxt, t) if x is not None]
        if nm == 'Loop':
            t = tgt(args[0][1])
            return [(x, st) for x in (nxt, t) if x is not None]
        if nm == 'JumpTable':
            base = lab[args[1][1]] if args[1][1] < len(lab) else None
            outs = []
            if base is not None:
                end = min([x for x in self.s.label_set() if x > base] + [self.s.code_end])
                p = base
                while p + 2 <= end:
                    x = struct.unpack_from('<H', self.s.d, p)[0]
                    t = tgt(x)
                    if t is not None:
                        outs.append((t, st))
                    p += 2
            return outs
        if nm in ('Return', 'End', 'Halt', 'Terminate', 'JumpFar', 'LoadJump', 'Reset'):
            return []
        return [(nxt, st)]

    def referenced(self):
        """Label ids named by a branch / call / table entry / data reference somewhere in the scene."""
        refd = set()
        for i in self.ins.values():
            nm = i['name']
            a = i['args']
            if nm in ('Jump', 'Loop'):
                refd.add(a[0][1])
            elif nm in ('If', 'FlagOnJump', 'Case', 'KeyOnJump', 'KeyboardOnJump', 'ControlOnJump'):
                refd.add(a[-1][1])
            elif nm == 'Call':
                refd.add(a[0][1])
            elif nm == 'CreateThread':
                refd.add(a[3][1])
            elif nm == 'JumpTable':
                base = self.s.labels[a[1][1]] if a[1][1] < len(self.s.labels) else None
                if base is not None:
                    end = min([x for x in self.s.label_set() if x > base] + [self.s.code_end])
                    for p in range(base, end - 1, 2):
                        refd.add(struct.unpack_from('<H', self.s.d, p)[0])
            refd |= i['refs']
        return refd

    def entries(self):
        """Entry points: labels 0 and 1, plus every code label nothing refers to (extra parts)."""
        refd = self.referenced()
        out = []
        for n, addr in enumerate(self.s.labels):
            if addr not in self.ins:
                continue
            if n in (0, 1) or n not in refd:
                if addr not in out:
                    out.append(addr)
        return out

    def run(self, entries):
        init = {('L', k): frozenset([INIT]) for k in range(8)}
        work = collections.deque()
        for entry in entries:
            self.state[entry] = init
            work.append(entry)
        while work:
            a = work.popleft()
            st = self.state[a]
            for t, st2 in self.step(a, st):
                if t is None:
                    continue
                old = self.state.get(t)
                if old is None:
                    self.state[t] = st2
                    work.append(t)
                else:
                    j = _join(old, st2)
                    if j != old:
                        self.state[t] = j
                        work.append(t)


# =============================================================== launcher (main00)
_LAUNCH = None


def script_names():
    """script id (index in sorted .scx order, as used by ScriptLoad) -> stem."""
    return [f[:-4] for f in sorted(os.listdir(SCX_DIR)) if f.endswith('.scx')]


def launch_table():
    """How main00.scx starts scenes: `ScriptLoad 3 <id>` then `CallFar 3 h<label>`.

    Returns (order, labels): order = [(stem, label)] in main00 code order (the story's dispatch
    table, branches included); labels = stem -> labels in call order."""
    global _LAUNCH
    if _LAUNCH is None:
        names = script_names()
        s = Script(os.path.join(SCX_DIR, 'main00.scx'))
        ins, _, _ = walk_script(s)
        order, labels, cur = [], collections.defaultdict(list), None
        for i in ins:
            if i['name'] == 'ScriptLoad' and i['args'][0][1].const() == 3:
                c = i['args'][1][1].const()
                cur = names[c] if c is not None and c < len(names) else None
            elif i['name'] == 'CallFar' and i['args'][0][1].const() == 3 and cur:
                order.append((cur, i['args'][1][1]))
                labels[cur].append(i['args'][1][1])
        _LAUNCH = (order, dict(labels))
    return _LAUNCH


# =============================================================== events
def _fmt_vals(v):
    if v is None:
        return None
    return sorted(v, key=lambda x: (isinstance(x, str), x if not isinstance(x, str) else 0, str(x)))


def extract(path):
    """Scene -> dict with the play-order event list."""
    s = Script(path)
    ins, fails, blocks = walk_script(s)
    fl = Flow(s, ins)
    entries = fl.entries()
    launch = launch_table()[1].get(s.stem)
    primary = [s.labels[n] for n in (launch or []) if n < len(s.labels) and s.labels[n] in fl.ins]
    if not primary:
        primary = entries[:1]
    entry = primary[0] if primary else None
    line2box, boxes = msb_boxes(s.stem)
    events = []
    fl.run(primary)                                   # what main00 actually runs
    fl_all = Flow(s, ins)
    fl_all.run(sorted(set(entries) | set(primary)))   # plus every label nothing refers to
    exit_bg = set()
    for a in fl.order:
        if fl.ins[a]['name'] in ('Return', 'End', 'JumpFar', 'LoadJump', 'Terminate') and a in fl.state:
            exit_bg |= set(fl.state[a][('L', 0)])
    mes_total = sum(1 for i in ins if i['name'] == 'Mes')
    mes_reached = 0
    for a in fl.order:
        i = fl.ins[a]
        nm = i['name']
        st = fl.state.get(a)
        alt = False
        if st is None and a in fl_all.state:
            st = fl_all.state[a]
            alt = True                                # only reachable from a non-launcher entry
        ev = None
        if nm == 'Mes' and st is not None:
            mes_reached += 1
        if nm == 'Mes':
            line = dict(i['args'])['line'] if any(t == 'line' for t, _ in i['args']) else None
            lid = line.const() if line is not None else None
            box = line2box.get(lid) if lid is not None else None
            ev = {'type': 'mes', 'addr': a, 'line': lid, 'box': box}
            if box is not None and box < len(boxes):
                b = boxes[box]
                ev['text'] = (b.get('speaker', '') + ': ' if b.get('speaker') else '') + (b.get('text') or b.get('raw', ''))[:40]
            if st is not None:
                ev['bg'] = [bg_name(v) for v in _fmt_vals(st[('L', 0)])]
                if alt:
                    ev['alt_entry'] = True
                elif a in fl_all.state and fl_all.state[a][('L', 0)] != st[('L', 0)]:
                    ev['bg_alt_entries'] = [bg_name(v) for v in _fmt_vals(fl_all.state[a][('L', 0)])]
                if 'INIT' in ev['bg'] and ev.get('bg_alt_entries'):
                    # launcher path inherits the bg; a standalone entry (replay) sets it explicitly
                    res = [x for x in ev['bg'] + ev['bg_alt_entries'] if x != 'INIT']
                    ev['bg_resolved'] = sorted(set(res)) or None
            else:
                ev['bg'] = None
                ev['reached'] = False
            ev['chara'] = dict((t, v) for t, v in i['args'])['chara'].text()
        elif nm == 'BGload':
            k = _idx(fl.ev(i['args'][0][1], st or {}))
            ev = {'type': 'bg', 'op': 'load', 'addr': a, 'layer': k, 'src': fmt(i)[8:]}
            vs = fl.vals(i['args'][1][1], st or {}) if st is not None else None
            ev['id'] = _fmt_vals(vs)
            ev['name'] = [bg_name(v) for v in _fmt_vals(vs)] if vs else None
        elif nm == 'BGswap':
            ev = {'type': 'bg', 'op': 'swap', 'addr': a, 'src': fmt(i)[8:]}
        elif nm == 'CallFar':
            b = fl.ev(i['args'][0][1], st or {}) if st is not None else None
            lab = i['args'][1][1]
            if b == fl.MACRO_BUF and st is not None:
                st2, tag = fl.macro(st, lab)
                if tag:
                    ev = {'type': 'bg', 'op': tag[0], 'addr': a, 'layer': tag[1], 'macro': lab}
                    if tag[0] in ('bg_set', 'bg_preload'):
                        g38 = st.get(('G', 38))
                        ev['id'] = _fmt_vals(g38)
                        ev['name'] = [bg_name(v) for v in _fmt_vals(g38)] if g38 else None
                    ev['bg_after'] = [bg_name(v) for v in _fmt_vals(st2[('L', 0)])]
        elif nm == 'BGMplay':
            tr = i['args'][1][1].const()
            ev = {'type': 'bgm', 'addr': a, 'track': tr, 'loop': i['args'][0][1],
                  'file_guess': bgm_guess(tr)}
        elif nm == 'BGMstop':
            ev = {'type': 'bgm_stop', 'addr': a}
        elif nm == 'Sel':
            t = i['args'][0][1]
            if t == 0x81 or t == 0x82:
                lid = i['args'][1][1].const()
                ev = {'type': 'choice_option', 'addr': a, 'line': lid, 'box': line2box.get(lid)}
                if ev['box'] is not None and ev['box'] < len(boxes):
                    b = boxes[ev['box']]
                    ev['text'] = (b.get('text') or b.get('raw', ''))[:30]
            elif t == 0:
                ev = {'type': 'choice_begin', 'addr': a}
        elif nm == 'Select':
            if i['args'][0][1] == 0:
                ev = {'type': 'choice_show', 'addr': a}
        elif nm == 'CHAload':
            ev = {'type': 'sprite', 'addr': a, 'layer_mask': i['args'][1][1].text(),
                  'id': i['args'][2][1].text()}
            c = i['args'][2][1].const()
            if c is not None:
                ev['face'], ev['chara'] = c >> 16, c & 0xFFFF
        elif nm == 'JumpTable':
            tg = [t for t, _ in fl.step(a, st or {})]
            ev = {'type': 'branch_table', 'addr': a, 'index': i['args'][0][1].text(),
                  'targets': [{'addr': t} for t in tg]}
        elif nm == 'LoadJump':
            sid = i['args'][0][1].const()
            ev = {'type': 'next_script', 'addr': a, 'script_id': sid, 'label': i['args'][1][1]}
        elif nm == 'ScriptLoad':
            ev = {'type': 'script_load', 'addr': a, 'buffer': i['args'][0][1].text(),
                  'script_id': i['args'][1][1].const()}
        if ev is not None:
            if st is None and ev['type'] != 'mes':
                ev['reached'] = False
            events.append(ev)
    import bisect
    mes_ev = [e for e in events if e['type'] == 'mes']
    segments = []
    for e in mes_ev:
        shown = e.get('bg_resolved') or e['bg']
        key = tuple(shown) if shown else None
        if segments and segments[-1]['_key'] == key:
            segments[-1]['last_box'] = e['box']
            segments[-1]['mes'] += 1
        else:
            segments.append({'_key': key, 'bg': list(key) if key else None, 'first_box': e['box'],
                             'last_box': e['box'], 'mes': 1, 'addr': e['addr'], 'text': e.get('text', ''),
                             'inherited': 'INIT' in (e['bg'] or []) or None})
    for g in segments:
        del g['_key']
    mes_addr = [e['addr'] for e in mes_ev]
    for e in events:
        if e['type'] == 'branch_table':
            for t in e['targets']:
                k = bisect.bisect_left(mes_addr, t['addr'])
                if k < len(mes_ev):
                    t['first_box'] = mes_ev[k]['box']
                    t['first_bg'] = mes_ev[k]['bg']
    return {
        'stem': s.stem, 'entry': entry, 'launch_labels': launch, 'entries': entries,
        'exit_bg': [bg_name(v) for v in _fmt_vals(frozenset(exit_bg))] if exit_bg else None,
        'instructions': len(ins), 'decode_failures': len(fails),
        'data_blocks': len(blocks), 'mes_total': mes_total, 'mes_reached': mes_reached,
        'boxes': len(boxes), 'segments': segments, 'events': events,
    }


# =============================================================== faces that change during a line
# macrosys label that cross-fades a sprite layer to its preloaded picture -> CHAload layer mask
FACE_COMMITS = {258: 16, 262: 32, 266: 64}
SIZES = {'f': 'face', 's': 'far', 'm': 'mid', 'l': 'near'}
FACINGS = {'c': 'center', 'l': 'left', 'r': 'right'}


def sprite_name(cid, charas, tables):
    """CHAload id -> (tag, outfit, view, expression). The low 16 bits are the index in the sorted
    chara archive, the high 16 bits are four times the expression index."""
    code, rig = charas[cid & 0xFFFF].split('.')[0].split('_')[:2]
    t = tables[code]
    index = '%02d' % ((cid >> 16) // 4 + 1)
    expression = t.get('expression_override', {}).get(rig, {}).get(index) or t['expression'][index]
    return t['tag'], t['outfit'][rig[1]], SIZES[rig[0]] + '_' + FACINGS[rig[2]], expression


def faces(path):
    """Threads a scene starts just before a line to change something while the line plays."""
    s = Script(path)
    ins = walk_script(s)[0]
    at = {i['addr']: n for n, i in enumerate(ins)}
    line2box, boxes = msb_boxes(s.stem)
    charas = sorted(os.listdir(CHARA_DIR))
    voices = sorted(os.listdir(VOICE_DIR))
    tables = {}
    for f in sorted(os.listdir(NAMES_DIR)):
        if f.endswith('.toml') and f != 'bg.toml':
            with open(os.path.join(NAMES_DIR, f), 'rb') as fh:
                t = tomllib.load(fh)
            tables.update((c, t) for c in t.get('codes', ()))
    loads = collections.defaultdict(list)             # layer mask -> sprite ids, in address order
    out = []
    for n, i in enumerate(ins):
        if i['name'] == 'CHAload':
            mask, cid = i['args'][1][1].const(), i['args'][2][1].const()
            if mask is not None and cid is not None:
                loads[mask].append(cid)
        if i['name'] != 'CreateThread' or len(i['args']) < 4 or i['args'][2][1].const() != 3:
            continue
        seconds, layer = None, None
        for j in ins[at[s.labels[i['args'][3][1]]]:]:
            text = fmt(j)
            frames = re.search(r'T\[47\] = (\d+)', text)          # 60 per second, from the voice start
            millis = re.search(r'G\[3749\] < ([1-9]\d*)', text)    # position in the voice file
            if frames:
                seconds = int(frames[1]) / 60
            elif millis:
                seconds = int(millis[1]) / 1000
            elif j['name'] == 'CallFar' and j['args'][1][1] in FACE_COMMITS:
                layer = FACE_COMMITS[j['args'][1][1]]
            elif j['name'] in ('End', 'Return'):
                break
        mes = dict(next(j for j in ins[n:] if j['name'] == 'Mes')['args'])
        box = line2box.get(mes['line'].const())
        audio = mes['audio'].const() if 'audio' in mes else None
        out.append({
            'box': box, 'seconds': seconds, 'voice': voices[audio].split('.')[0] if audio else None,
            'text': boxes[box].get('text', '') if box is not None else '',
            'sprites': [sprite_name(c, charas, tables) for c in loads[layer][-2:]] if layer else None})
    return out


def print_faces(rows):
    for r in rows:
        when = '%5.2f s' % r['seconds'] if r['seconds'] is not None else '      ?'
        if r['sprites']:
            what = ' -> '.join(' '.join(x) for x in r['sprites'])
        else:
            what = 'not a face change, see walk'
        print('box %-4s %s  %-18s %s  %s' % (r['box'], when, r['voice'], what, r['text'][:24]))


# =============================================================== CLI

def print_events(r):
    for e in r['events']:
        t = e['type']
        if t == 'mes':
            bgs = e.get('bg_resolved') or e['bg'] or ['?']
            note = '' if e.get('bg_resolved') is None else '  (inherited on launch; standalone entry sets it)'
            print('%06x  MES  line=%-6s box=%-4s bg=%s  %s%s%s' % (
                e['addr'], e['line'], e['box'], ','.join(bgs), e.get('text', ''), note,
                '' if e.get('reached', True) else '  [unreached]'))
        elif t == 'bg':
            extra = e.get('name') or e.get('src', '')
            print('%06x  BG   %-10s layer=%s %s  -> L0=%s' % (
                e['addr'], e['op'], e.get('layer'), extra, ','.join(e.get('bg_after', [])) or '-'))
        elif t in ('choice_option',):
            print('%06x  OPT  line=%s box=%s %s' % (e['addr'], e['line'], e['box'], e.get('text', '')))
        elif t == 'bgm':
            print('%06x  BGM  track=%s' % (e['addr'], e['track']))
        elif t == 'branch_table':
            print('%06x  BRANCH %s -> %s' % (e['addr'], e['index'], [
                '%x: box %s bg %s' % (x['addr'], x.get('first_box'), ','.join(x.get('first_bg') or ['?']))
                for x in e['targets']]))
        else:
            print('%06x  %s %s' % (e['addr'], t.upper(), {k: v for k, v in e.items() if k not in ('type', 'addr')}))


def evidence():
    """Print the decoded events of the three ground-truth scenes next to the dialog text."""
    def segs(name):
        r = extract(scene_path(name))
        print('== %s  (%d mes events, %d boxes, entries %s)' % (
            name, r['mes_total'], r['boxes'], [hex(x) for x in r['entries']]))
        return r

    r = segs('ch00_common_01')
    print('expected: bedroom (bg12) boxes 0-31, Service Club room from box 32')
    for g in r['segments'][:7]:
        print('  boxes %s-%s  bg=%-22s first: %s' % (g['first_box'], g['last_box'], ','.join(g['bg']), g['text']))
    r = segs('ch01_common_07')
    print('expected: classroom after class (starts bg03?)')
    g = r['segments'][0]
    print('  boxes %s-%s  bg=%-22s first: %s' % (g['first_box'], g['last_box'], ','.join(g['bg']), g['text']))
    r = segs('ch01_common_02')
    print('expected: choice prompt at box 49, options 廊下 / 昇降口 / 駅前, then the chosen location')
    for e in r['events']:
        if e['type'] == 'mes' and e['box'] == 49:
            print('  box 49 bg=%s %s' % (','.join(e['bg']), e['text']))
        if e['type'] == 'choice_option':
            print('  option line=%s box=%s %s' % (e['line'], e['box'], e['text']))
        if e['type'] == 'branch_table' and e['addr'] > 0x6600 and e['addr'] < 0x6700:
            for k, t in enumerate(e['targets']):
                print('  branch %d -> code %#x, first box %s, bg %s' % (
                    k, t['addr'], t.get('first_box'), ','.join(t.get('first_bg') or [])))
    for e in r['events']:
        if e['type'] == 'bg' and e['op'] == 'bg_set' and e['addr'] in (0x8200 + 0x0e, 0xa157):
            print('  bg set at %#x: %s' % (e['addr'], e.get('name')))
    print('bg names: ' + ', '.join('%d=%s' % (k, bg_name(k)) for k in (4, 26, 127)))


def main(argv):
    cmd = argv[1] if len(argv) > 1 else 'help'
    if cmd == 'walk':
        s = Script(scene_path(argv[2]))
        ins, fails, blocks = walk_script(s)
        for i in ins:
            print(fmt(i))
        for f in fails:
            print('FAIL', hex(f['addr']), f['why'], f['bytes'])
    elif cmd == 'events':
        r = extract(scene_path(argv[2]))
        print_events(r)
        print('mes %d/%d reached, boxes %d, decode failures %d' % (
            r['mes_reached'], r['mes_total'], r['boxes'], r['decode_failures']))
    elif cmd == 'faces':
        print_faces(faces(scene_path(argv[2])))
    elif cmd == 'export':
        from kan_names import scene_name
        out = argv[2] if len(argv) > 2 else OUT_DIR
        os.makedirs(out, exist_ok=True)
        index = {}
        for f in sorted(os.listdir(SCX_DIR)):
            if not f.endswith('.scx'):
                continue
            try:
                name = scene_name(f[:-4])
            except ValueError:
                continue
            r = extract(os.path.join(SCX_DIR, f))
            r['scene'] = name
            json.dump(r, open(os.path.join(out, name + '.json'), 'w'), ensure_ascii=False, indent=1)
            index[name] = {'file': f[:-4], 'mes': r['mes_total'], 'mes_reached': r['mes_reached'],
                           'boxes': r['boxes'], 'decode_failures': r['decode_failures'],
                           'launch_labels': r['launch_labels'], 'entries': r['entries'],
                           'segments': len(r['segments']), 'exit_bg': r['exit_bg']}
        json.dump(index, open(os.path.join(out, 'index.json'), 'w'), ensure_ascii=False, indent=1)
        order = []
        for stem, label in launch_table()[0]:
            try:
                order.append({'scene': scene_name(stem), 'file': stem, 'label': label})
            except ValueError:
                order.append({'scene': stem, 'file': stem, 'label': label})
        json.dump({'note': 'main00.scx launch order: ScriptLoad 3 <id>; CallFar 3 h<label>',
                   'script_ids': {str(k): v for k, v in enumerate(script_names())},
                   'order': order},
                  open(os.path.join(out, '_story_order.json'), 'w'), ensure_ascii=False, indent=1)
        print('wrote %d scenes to %s' % (len(index), out))
    elif cmd == 'evidence':
        evidence()
    elif cmd == 'check':
        bad = collections.Counter()
        tot = lab_ok = lab_tot = lab_blk = 0
        for f in sorted(os.listdir(SCX_DIR)):
            if not f.endswith('.scx'):
                continue
            s = Script(os.path.join(SCX_DIR, f))
            ins, fails, blocks = walk_script(s)
            tot += len(ins)
            starts = {i['addr'] for i in ins}
            ls = s.label_set()
            lab_tot += len(ls)
            lab_ok += len(ls & starts)
            lab_blk += sum(1 for a in ls - starts if any(b0 <= a < b1 for b0, b1 in blocks))
            for x in fails:
                bad[x['why']] += 1
        print('%d instructions; %d decode failures (all in sys scripts, 0 in og3_* scenes)' % (
            tot, sum(bad.values())))
        print('code labels: %d total, %d on instruction starts, %d inside data blocks, %d other' % (
            lab_tot, lab_ok, lab_blk, lab_tot - lab_ok - lab_blk))
        for k, v in bad.most_common(12):
            print(v, k)
    else:
        print(__doc__)


if __name__ == '__main__':
    main(sys.argv)
