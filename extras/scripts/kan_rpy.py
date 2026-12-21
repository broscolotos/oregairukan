#!/usr/bin/env python3
"""Write the first draft of a story scene as Ren'Py script.

  python3 extras/scripts/kan_rpy.py ch00_common_01

Reads the decoded scene (.omp/scratch/script/mes/<scene>.json from kan_mes.py and
.omp/scratch/script/scx/<scene>.json from kan_scx.py) and writes game/story/<chNN>/<scene>.rpy:
the dialogue with its speakers, the background changes, and whether each change is a cut or a
dissolve. Music, sprites and voice are not written; add them by hand.

The draft is the start of a hand-edited file, so an existing scene file is never overwritten.
Delete it first to draft it again. A scene with choices, or with control codes still in its text,
is refused: write it by hand.

A speaker becomes a character variable when game/characters.rpy defines its tag and the speaker
is the character's main Japanese name (the first name for that tag in kan_names.SPEAKER_TAGS).
Every other speaker (extras, first-name and chat-name variants) is written as a plain string,
so the variant name still shows.
"""
import json, re, sys
from pathlib import Path
from kan_names import SPEAKER_TAGS

ROOT = Path(__file__).resolve().parents[2]
MES = ROOT / '.omp/scratch/script/mes'
SCX = ROOT / '.omp/scratch/script/scx'
CHARACTERS = ROOT / 'game/characters.rpy'
DISSOLVE = {'bg_commit'}  # a load followed by a commit cross-fades; bg_set is a cut
CODE = re.compile(r'\{[0-9a-f]{2}\}')


def quote(s):
    s = s.replace('\\', '\\\\').replace('"', '\\"')
    for c in '{[%':
        s = s.replace(c, c * 2)
    return f'"{s}"'


def known_characters():
    """tag -> main Japanese name, for every tag game/characters.rpy defines."""
    text = CHARACTERS.read_text(encoding='utf-8')
    main = {}
    for name, tag in SPEAKER_TAGS.items():
        main.setdefault(tag, name)
    tags = re.findall(r'^define (\w+) = Character\(', text, re.M)
    return {tag: main[tag] for tag in tags if tag in main}


def speaker(box, known):
    """The Ren'Py speaker of a box: a character variable, a quoted name, or None for narration."""
    if not box['speaker']:
        return None
    m = re.fullmatch(r'(.+) \((\w+)\)', box['speaker'])
    name, tag = m.groups() if m else (box['speaker'], None)
    return tag if known.get(tag) == name else quote(name)


def fades(scx):
    """box number -> True when the background changed with a cross-fade just before that box."""
    out, ops = {}, set()
    for ev in scx['events']:
        if ev['type'] == 'bg':
            ops.add(ev['op'])
        elif ev['type'] == 'mes':
            out[ev['box']] = bool(ops & DISSOLVE)
            ops = set()
    return out


def draft(scene):
    boxes = json.loads((MES / f'{scene}.json').read_text(encoding='utf-8'))
    scx = json.loads((SCX / f'{scene}.json').read_text(encoding='utf-8'))
    known, fade = known_characters(), fades(scx)
    lines = [f'# {scene} ({scx["stem"]})', f'label {scene}:']
    for b in boxes:
        i = b['i']
        if 'text' not in b or b.get('prompt'):
            sys.exit(f'{scene} box {i}: choice or system text, write this scene by hand')
        if CODE.search(b['text']):
            sys.exit(f'{scene} box {i}: control code left in the text, write this scene by hand')
        bg = b.get('bg')
        if isinstance(bg, list):
            sys.exit(f'{scene} box {i}: more than one possible background, write this scene by hand')
        if bg:
            lines += [''] * (len(lines) > 2) + [f'    scene {bg}' + (' with dissolve' if fade.get(i) else '')]
        who = speaker(b, known)
        lines.append(f'    {who} {quote(b["text"])}' if who else f'    {quote(b["text"])}')
    lines += ['    return', '']
    return '\n'.join(lines)

if __name__ == '__main__':
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    scene = sys.argv[1]
    out = ROOT / 'game/story' / scene[:4] / f'{scene}.rpy'
    split = out.with_suffix('')
    if out.exists() or split.is_dir():
        sys.exit(f'{(split if split.is_dir() else out).relative_to(ROOT)} exists; delete it to draft it again')
    text = draft(scene)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text, encoding='utf-8')
    print(out.relative_to(ROOT))
