#!/usr/bin/env python3
"""Decode Oregairu Kan .msb (MES) message tables into JSON.

Usage: kan_mes.py <mes00 dir> <out dir> [<scx export dir>]   (files are named by kan_names.scene_name; index.json maps back to the original stem)

MES layout (little endian):
  "MES\\0", u32 version(1), u32 count, u32 data_start,
  count x (u32 message_id, u32 box_offset), then the text stream.
message_id is 100 x the box number; box_offset is where that box starts in the stream
(the .scx script shows a box by its message id).
Body: sequence of  01 <name> 02 <text> 03  records ('ff' joins/ends them).
Text units: 2 bytes, big-endian, 0x8000|glyph_index. glyph_index addresses the
64-column x 48px cell atlas system/font.png; kan_glyphs.json maps it to a char.
Units >= 0xe000 and single bytes are control codes and are kept as {xx} tokens.
"""
import json, struct, sys, pathlib
from kan_names import scene_name, speaker_label
import kan_bg

GLYPHS = {int(k): v for k, v in json.load(open(pathlib.Path(__file__).with_name('kan_glyphs.json'))).items()}
MAX_GLYPH = 7552

def decode_body(b):
    out, i = [], 0
    while i < len(b):
        c = b[i]
        if 0x80 <= c < 0x80 + (MAX_GLYPH >> 8) + 1 and i + 1 < len(b):
            u = ((c << 8) | b[i + 1]) - 0x8000
            if u < MAX_GLYPH:
                out.append(GLYPHS.get(u, '<%d>' % u)); i += 2; continue
        out.append('{%02x}' % c); i += 1
    return ''.join(out)

def read_stream(path):
    """The text stream: everything after the header table."""
    d = open(path, 'rb').read()
    magic, ver, n, ds = struct.unpack('<4sIII', d[:16])
    assert magic == b'MES\0', path
    return d[ds:]

def parse_boxes(stream):
    """Split on 0xff, then {01}name{02}text{03}. Narration has no name.
    Anything else (choices, system text) keeps its raw decoded form."""
    boxes = []
    # 0xff can also be the low byte of a glyph unit, so split after decoding.
    for txt in decode_body(stream).split('{ff}'):
        if not txt:
            continue
        if txt == 'JPN':
            continue
        if txt.startswith('{01}') and '{02}' in txt and txt.endswith('{03}'):
            name, body = txt[4:-4].split('{02}', 1)
            boxes.append({'speaker': speaker_label(name), 'text': body})
        elif txt.startswith('{01}') and '{02}' in txt and txt.endswith('{18}'):
            # box that ends in a choice prompt; the options follow as raw items
            name, body = txt[4:-4].split('{02}', 1)
            boxes.append({'speaker': speaker_label(name), 'text': body, 'prompt': True})
        elif txt.endswith('{03}') and not txt.startswith('{'):
            boxes.append({'speaker': '', 'text': txt[:-4]})
        else:
            boxes.append({'raw': txt})
    for i, b in enumerate(boxes):
        b['i'] = i
    return boxes

def bg_label(stem, table):
    """'bg12c' -> 'bg hachiman_room night'; 'color:ff000000' -> 'black'."""
    if stem.startswith('color:'):
        return {'ff000000': 'black', 'ffffffff': 'white'}.get(stem[6:], '#' + stem[8:])
    try:
        return ' '.join(kan_bg.new_location(stem, table)[0])
    except KeyError:
        return stem


def annotate_bg(boxes, scx_json, table):
    """Put "bg" on the first box of every background segment found by kan_scx.py.
    A box without "bg" keeps the background of the box before it."""
    for seg in json.load(open(scx_json))['segments']:
        if seg['first_box'] is None or not seg['bg'] or seg['bg'] == ['INIT']:
            continue
        labels = [bg_label(b, table) for b in seg['bg']]
        boxes[seg['first_box']]['bg'] = labels[0] if len(labels) == 1 else labels


if __name__ == '__main__':
    src, dst = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2]); dst.mkdir(parents=True, exist_ok=True)
    scx = pathlib.Path(sys.argv[3]) if len(sys.argv) > 3 else None
    table = kan_bg.load_table()
    index = {}
    for f in sorted(src.glob('*.msb')):
        name = scene_name(f.stem)
        assert name not in index, name
        index[name] = f.stem
        boxes = parse_boxes(read_stream(f))
        if scx and (scx / (name + '.json')).exists():
            annotate_bg(boxes, scx / (name + '.json'), table)
        json.dump(boxes, open(dst / (name + '.json'), 'w'), ensure_ascii=False, indent=1)
    json.dump(dict(sorted(index.items())), open(dst / 'index.json', 'w'), indent=1)
