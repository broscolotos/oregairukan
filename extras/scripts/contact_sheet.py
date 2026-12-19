#!/usr/bin/env python3
"""Contact sheet of one character for naming outfits and expressions.

Usage: contact_sheet.py <input_dir> <code> <out.png> [--size l] [--facing c] [--height 360]

<input_dir> is the rip folder with <code>_<rig>.webp + <code>_<rig>_.mvl pairs (.omp/fixtures/chara).
<code> is the three letter rip code (yuk); size and facing are rig letters in lowercase.
Rows are outfit letters, columns are expression indices, each cell the idle frame (closed mouth).
Every cell is labelled with the rip letters, so names can be written into
extras/scripts/names/<tag>.toml. Inputs are only read.
"""
import argparse
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from PIL import Image, ImageDraw

import mvl_split


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("input_dir")
    ap.add_argument("code")
    ap.add_argument("out")
    ap.add_argument("--size", default="l", choices=list("flms"))
    ap.add_argument("--facing", default="c", choices=list("clr"))
    ap.add_argument("--height", type=int, default=360)
    args = ap.parse_args()

    cells = {}      # (outfit, index) -> idle RGBA array
    for f in sorted(os.listdir(args.input_dir)):
        m = mvl_split.FILE_RE.match(f)
        if not m or m["code"] != args.code or m["rig"][0] != args.size or m["rig"][2] != args.facing:
            continue
        mvl = os.path.join(args.input_dir, f)
        atlas = os.path.join(args.input_dir, f"{m['code']}_{m['rig']}.webp")
        exprs = [(idx, idx, p) for idx, p in sorted(mvl_split.group_pieces(mvl, m["rig"]).items())]
        states = mvl_split.load_rig(atlas, exprs, f)[0]
        for s in states:
            cells[(m["rig"][1], s.name)] = s.full(0)
    if not cells:
        sys.exit(f"no rigs for code {args.code} size {args.size} facing {args.facing} in {args.input_dir}")

    outfits = sorted({o for o, _ in cells})
    exprs = sorted({e for _, e in cells})
    h = args.height
    first = next(iter(cells.values()))
    w = int(first.shape[1] * h / first.shape[0])
    pad = 18
    sheet = Image.new("RGB", (len(exprs) * w, len(outfits) * (h + pad)), (90, 90, 90))
    draw = ImageDraw.Draw(sheet)
    for r, o in enumerate(outfits):
        for c, e in enumerate(exprs):
            x, y = c * w, r * (h + pad)
            draw.text((x + 4, y + 3), f"{o} {e}", fill=(255, 255, 0))
            arr = cells.get((o, e))
            if arr is None:
                continue
            im = Image.fromarray(arr, "RGBA").resize((w, h))
            sheet.paste(im, (x, y + pad), im)
    sheet.save(args.out)
    print(f"{args.out}: outfits {''.join(outfits)}, expressions {exprs[0]}..{exprs[-1]} ({len(cells)} cells)")


if __name__ == "__main__":
    main()
