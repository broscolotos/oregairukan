#!/usr/bin/env python3
"""Rename the ripped BGM and sound effects to readable names.

  python3 extras/scripts/kan_audio.py apply [--dry-run]
  python3 extras/scripts/kan_audio.py name se04_13      # -> sfx/doors/se04_13_door_knock.ogg

The names come from names/audio/bgm.toml and names/audio/sfx.toml. The original file name stays at
the front, so a name still leads back to the original game's track or sound id:

  bgm/bgm08.ogg          -> bgm/bgm08_morning_comes_over_them_loop.ogg
  bgm/bgm08nl.ogg        -> bgm/bgm08_morning_comes_over_them_end.ogg
  sfx/doors/se04_13.ogg  -> sfx/doors/se04_13_door_knock.ogg       (the folder stays)

A sound or track with no entry keeps its current name. names/audio/audio_files.json maps every
original stem to its current path, so a later run (after editing a table) renames again, and every
"audio/..." path in game/**/*.rpy is rewritten to the new name (case-insensitively, which also
fixes paths written in the wrong case).
"""
import argparse, json, re, sys, tomllib
from pathlib import Path

HERE = Path(__file__).resolve().parent
NAMES = HERE / 'names' / 'audio'
STATE = NAMES / 'audio_files.json'
GAME = HERE.parents[1] / 'game'
AUDIO = GAME / 'audio'


def load_tables():
    t = {}
    for kind in ('bgm', 'sfx'):
        p = NAMES / f'{kind}.toml'
        t[kind] = tomllib.load(open(p, 'rb'))[kind] if p.exists() else {}
    return t


def new_location(stem, current, t):
    """Original stem + its current path (relative to game/audio) -> the path it should have."""
    m = re.fullmatch(r'bgm(\d+)(nl)?', stem)
    if m:
        name = t['bgm'].get(m.group(1))
        if name is None:
            return current
        return f'bgm/bgm{m.group(1)}_{name}_{"end" if m.group(2) else "loop"}.ogg'
    name = t['sfx'].get(stem)
    if name is None:
        return current
    return f'{current.rsplit("/", 1)[0]}/{stem}_{name}.ogg'


def plan(t):
    state = json.load(open(STATE))
    moves, targets = [], {}
    for stem, cur in sorted(state.items()):
        rel = new_location(stem, cur, t)
        if rel in targets:
            sys.exit(f'name collision: {stem} and {targets[rel]} both -> {rel}')
        targets[rel] = stem
        moves.append((stem, cur, rel))
    return moves


def rewrite_references(renames, dry):
    """Replace every "audio/<old>" string in game/**/*.rpy with "audio/<new>"."""
    if not renames:
        return
    table = {old.lower(): new for old, new in renames}
    pattern = re.compile('(["\'])audio/(' + '|'.join(re.escape(o) for o, _ in renames) + r')\1', re.I)
    for f in sorted(GAME.rglob('*.rpy')):
        if f.parts[len(GAME.parts)] in ('cache', 'tl', 'saves'):
            continue
        text = f.read_text(encoding='utf-8')
        new = pattern.sub(lambda m: f'{m.group(1)}audio/{table[m.group(2).lower()]}{m.group(1)}', text)
        if new != text:
            print(f'{f.relative_to(GAME.parent)}: {len(pattern.findall(text))} path(s)')
            if not dry:
                f.write_text(new, encoding='utf-8')


def apply(dry):
    moves = plan(load_tables())
    renames = [(cur, rel) for _, cur, rel in moves if cur != rel]
    for cur, rel in renames:
        print(f'{cur} -> {rel}')
        if not dry:
            dst = AUDIO / rel
            dst.parent.mkdir(parents=True, exist_ok=True)
            (AUDIO / cur).rename(dst)
    rewrite_references(renames, dry)
    if not dry:
        json.dump({stem: rel for stem, _, rel in moves}, open(STATE, 'w'), indent=1, sort_keys=True)
    print(f'{len(renames)} renamed, {len(moves) - len(renames)} unchanged')


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest='cmd', required=True)
    a = sub.add_parser('apply'); a.add_argument('--dry-run', action='store_true')
    n = sub.add_parser('name'); n.add_argument('stem')
    args = ap.parse_args()
    if args.cmd == 'apply':
        apply(args.dry_run)
    else:
        state = json.load(open(STATE))
        if args.stem not in state:
            sys.exit(f'unknown original name {args.stem!r}')
        print(new_location(args.stem, state[args.stem], load_tables()))
