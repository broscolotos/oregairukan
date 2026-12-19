#!/usr/bin/env python3
"""Split the ripped Oregairu Kan sprites into named Ren'Py layeredimage parts.

Usage:
  mvl_split.py <input_dir> <output_dir> [--names DIR] [--only TAG ...] [--image-prefix PREFIX]
               [--check-dir DIR] [--jobs N]

<input_dir> is one flat folder of rig pairs: <code>_<rig>.webp (the atlas) and <code>_<rig>_.mvl
(the layout), e.g. yuk_lal.webp + yuk_lal_.mvl. The rig letters are size, outfit, facing. Each layout
holds one piece per expression (YUK_LAL01, the whole figure) and three mouth overlays per expression
(YUK_LAL01L1, L2, L3 = closed, half, open). Face crops (size f) have empty mouth pieces.

Each character needs a name table <names>/<tag>.toml. Per character the script writes, under
<output_dir>/<tag>/<size>/<outfit>/<facing>/, a body, per expression a face layer and three mouth
frames (lossless WebP), and one <tag>/<tag>.rpy with a single layeredimage. Every run proves, from
the files on disk, that body + face + mouth == the expression piece rendered from the atlas, pixel
for pixel. The canvas of a rig is symmetric around the MVL origin, so the origin is the horizontal
centre of every image and the figure bottom is the image bottom.
"""
import argparse
import concurrent.futures as cf
import os
import re
import shutil
import struct
import sys
import tomllib

import numpy as np
from PIL import Image

FILE_RE = re.compile(r"^(?P<code>[a-z]{3})_(?P<rig>[a-z]{3})_\.mvl$")
# The 3-letter code inside a piece name is not checked: Haruno's hal_* files hold HAR_ pieces.
PIECE_RE = re.compile(r"^[A-Z]{3}_(?P<rig>[A-Z]{3})(?P<expr>\d{2})(?:L(?P<k>[1-3]))?$")
NAME_RE = re.compile(r"^[a-z][a-z0-9_]*$")
FRAME_MARGIN = 60   # px a piece may reach past the rig's median expression box before it is checked for frame lines

SIZE_WORD = {"f": "face", "s": "far", "m": "mid", "l": "near"}
SIZE_ORDER = ("face", "far", "mid", "near")
FACING_WORD = {"c": "center", "l": "left", "r": "right"}
FACING_ORDER = ("center", "left", "right")
GROUPS = ("outfit", "view", "expression")
# Words that would read as syntax inside a layeredimage block or collide with generated attributes.
RESERVED = {"speaking", "default", "null", "always", "attribute", "group", "image", "if", "elif", "else",
            "when", "at", "with", "as", "and", "or", "not", "expression", "outfit", "view", "auto",
            "multiple", "variant", "prefix", "behind", "onlayer", "zorder", "show", "hide", "scene"}
VIEW_WORDS = {f"{s}_{f}" for s in SIZE_WORD.values() for f in FACING_WORD.values()}

WEBP = dict(lossless=True, quality=75, method=4)
DARK_LUMA = 96      # a pixel counts as dark in the mouth when alpha > 127 and luma < this


class NameError_(ValueError):
    """A name table problem. The message names the character, rig and index."""


# ---------------------------------------------------------------- data

class State:
    def __init__(self, name, base, mouths, darks=None):
        self.name = name
        self.base = base        # H x W x 4 uint8, no mouth
        self.mouths = mouths    # list of H x W x 4 uint8, [] or 3 frames
        self.darks = darks      # dark pixel count per mouth frame, or None

    def full(self, k):
        if not self.mouths:
            return self.base
        return composite(self.base, self.mouths[k])


def composite(a, b):
    out = Image.alpha_composite(Image.fromarray(a, "RGBA"), Image.fromarray(b, "RGBA"))
    return np.array(out)


# ---------------------------------------------------------------- alpha

def load_rgba(path):
    """Load an image (the WebP atlas) as straight-alpha RGBA uint8 with rgb = 0 where a == 0. Returns (array, label)."""
    arr = np.array(Image.open(path).convert("RGBA"))
    a = arr[..., 3]
    semi = (a > 0) & (a < 255)
    label = "straight"
    if int(semi.sum()) >= 1000 and not (arr[..., :3].max(axis=-1)[semi] > a[semi]).any():
        label = "premultiplied->straight"
        rgb = arr[..., :3].astype(np.float32)
        af = a.astype(np.float32)[..., None]
        out = np.minimum(255.0, np.rint(rgb * 255.0 / np.maximum(af, 1.0)))
        arr = arr.copy()
        arr[..., :3] = np.where(af > 0, out, 0).astype(np.uint8)
    arr = np.ascontiguousarray(arr)
    arr[a == 0] = 0
    return arr, label


def load_layer(path):
    """Read a written layer back as straight RGBA with rgb = 0 where a == 0."""
    arr = np.array(Image.open(path).convert("RGBA"))
    arr[arr[..., 3] == 0] = 0
    return arr


def dark_count(frame, region):
    px = frame[region]
    luma = px[:, :3].astype(np.float32) @ np.array([0.299, 0.587, 0.114], np.float32)
    return int(((px[:, 3] > 127) & (luma < DARK_LUMA)).sum())


# ---------------------------------------------------------------- poses

def cluster_poses(states):
    """Agglomerative merge by saved opaque pixels. Returns [(state indices, rep index, shared mask)]."""
    n = len(states)
    bases = [s.base for s in states]
    u32 = [b.view("<u4").reshape(b.shape[:2]) for b in bases]
    opaque = [b[..., 3] > 0 for b in bases]
    cnt = [int(o.sum()) for o in opaque]
    ones = np.ones(bases[0].shape[:2], bool)
    clusters = {i: dict(states=[i], rep=i, mask=ones, cost=cnt[i], first=i) for i in range(n)}

    def merged(a, b):
        S = a["mask"] & b["mask"] & (u32[a["rep"]] == u32[b["rep"]])
        cost = int(np.count_nonzero(S & opaque[a["rep"]]))
        for s in a["states"] + b["states"]:
            cost += cnt[s] - int(np.count_nonzero(S & opaque[s]))
        return S, cost

    saving = {}
    ids = list(clusters)
    for x in range(len(ids)):
        for y in range(x + 1, len(ids)):
            a, b = clusters[ids[x]], clusters[ids[y]]
            saving[(ids[x], ids[y])] = a["cost"] + b["cost"] - merged(a, b)[1]
    nxt = n
    while saving:
        (ia, ib), best = max(saving.items(), key=lambda kv: (kv[1], -kv[0][0], -kv[0][1]))
        if best <= 0:
            break
        a, b = clusters.pop(ia), clusters.pop(ib)
        S, cost = merged(a, b)
        c = dict(states=a["states"] + b["states"], rep=a["rep"], mask=S, cost=cost,
                 first=min(a["first"], b["first"]))
        saving = {k: v for k, v in saving.items() if ia not in k and ib not in k}
        for oid, o in clusters.items():
            saving[(oid, nxt)] = o["cost"] + c["cost"] - merged(o, c)[1]
        clusters[nxt] = c
        nxt += 1
    poses = sorted(clusters.values(), key=lambda c: c["first"])
    return [(sorted(c["states"]), c["rep"], c["mask"]) for c in poses]


def split_poses(states):
    """Return (poses, bodies, faces): body image per pose, face image per state.

    States only share a pose when they share a canvas size, so a set kept on its own canvas gets its
    own body. Poses are numbered by their first state.
    """
    by_shape = {}
    for i, s in enumerate(states):
        by_shape.setdefault(s.base.shape[:2], []).append(i)
    found = []
    faces = [None] * len(states)
    for ids in by_shape.values():
        sub = [states[i] for i in ids]
        for idxs, rep, S in cluster_poses(sub):
            rb = sub[rep].base
            body = np.zeros_like(rb)
            body[S] = rb[S]
            for j in idxs:
                b = sub[j].base
                face = np.zeros_like(b)
                face[~S] = b[~S]
                faces[ids[j]] = face
            found.append(([ids[j] for j in idxs], ids[rep], S, body))
    found.sort(key=lambda p: p[0][0])
    poses = [(idxs, rep, S) for idxs, rep, S, _b in found]
    bodies = [b for _i, _r, _S, b in found]
    return poses, bodies, faces


LINE_ROWS, LINE_COLS = 0.9, 0.8   # a border line spans this share of the canvas width / height


def border_lines(img, y0, x0, shape):
    """Mask of long straight 'border line' pixels of an oversized set that reach outside the target canvas.

    Some rips carry a 1-5 px frame line near the edge of an enlarged canvas. A row (column) counts
    when its opaque pixels cover LINE_ROWS (LINE_COLS) of the width (height) and it reaches outside
    the target canvas (a column: mostly outside).
    """
    m = img[..., 3] > 0
    h, w = m.shape
    ys, xs = np.nonzero(m)
    out = (ys + y0 < 0) | (ys + y0 >= shape[0]) | (xs + x0 < 0) | (xs + x0 >= shape[1])
    out_rows = np.bincount(ys[out], minlength=h)
    out_cols = np.bincount(xs[out], minlength=w)
    row_n, col_n = m.sum(axis=1), m.sum(axis=0)
    rows = (out_rows > 0) & (row_n >= LINE_ROWS * w)
    # a vertical line lies mostly outside; a figure column only meets a horizontal line there
    cols = (col_n >= LINE_COLS * h) & (out_cols * 2 >= col_n)
    return m & (rows[:, None] | cols[None, :])



# ================================================================ name tables and rigs

class Table:
    """One <names>/<tag>.toml, validated for syntax only (coverage is checked against the rip)."""
    TOP = {"tag", "codes", "outfit", "expression", "expression_override"}

    def __init__(self, path):
        self.path = path
        stem = os.path.splitext(os.path.basename(path))[0]
        with open(path, "rb") as f:
            try:
                d = tomllib.load(f)
            except tomllib.TOMLDecodeError as e:
                raise NameError_(f"{stem}: {path}: {e}")
        extra = set(d) - self.TOP
        if extra:
            raise NameError_(f"{stem}: unknown key(s) {sorted(extra)} in {path}")
        for k in ("tag", "codes", "outfit", "expression"):
            if k not in d:
                raise NameError_(f"{stem}: missing '{k}' in {path}")
        self.tag = d["tag"]
        if self.tag != stem:
            raise NameError_(f"{stem}: tag {self.tag!r} does not match the file name")
        self.codes = [str(c).lower() for c in d["codes"]]
        if not self.codes or any(len(c) != 3 for c in self.codes):
            raise NameError_(f"{self.tag}: codes must be a list of 3-letter rip prefixes, got {d['codes']!r}")
        self.outfit = {}
        for k, v in d["outfit"].items():
            if len(k) != 1 or not k.isalpha():
                raise NameError_(f"{self.tag}: outfit key {k!r} is not one letter")
            if k.lower() in self.outfit:
                raise NameError_(f"{self.tag}: outfit letter {k.lower()!r} mapped twice")
            self.outfit[k.lower()] = v
        self.expression = {}
        for k, v in d["expression"].items():
            self._index(k)
            self.expression[k] = v
        self.override = {}
        for rig, m in d.get("expression_override", {}).items():
            if not re.fullmatch(r"[a-z]{3}", rig):
                raise NameError_(f"{self.tag}: expression_override rig {rig!r} must be <size><outfit><facing> "
                                 f"in lowercase, e.g. 'lal'")
            for k in m:
                self._index(k)
            self.override[rig] = dict(m)

    def _index(self, k):
        if not re.fullmatch(r"\d{2}", k):
            raise NameError_(f"{self.tag}: expression key {k!r} must be a two digit string like \"01\"")

    def all_names(self):
        names = [("outfit", n) for n in self.outfit.values()]
        names += [("expression", n) for n in self.expression.values()]
        for m in self.override.values():
            names += [("expression", n) for n in m.values()]
        return names


def check_word(tag, what, n):
    if not isinstance(n, str) or not NAME_RE.match(n):
        raise NameError_(f"{tag}: {what} name {n!r} must match [a-z][a-z0-9_]*")
    if n in RESERVED or n in VIEW_WORDS:
        raise NameError_(f"{tag}: {what} name {n!r} is reserved (layeredimage keyword, group name, "
                         f"'speaking' or a size_facing view word)")


def group_pieces(mvl_path, rig):
    """Return {index: {"base": quads, "mouths": {1: quads, 2: quads, 3: quads} or {}}} for one layout."""
    fname = os.path.basename(mvl_path)
    out = {}
    for name, quads in parse_mvl(mvl_path):
        m = PIECE_RE.match(name)
        if not m or m.group("rig").lower() != rig:
            raise ValueError(f"{fname}: piece {name!r} is not <CODE>_{rig.upper()}<NN>[L1-3]")
        e = out.setdefault(m.group("expr"), {"base": None, "mouths": {}})
        if m.group("k") is None:
            e["base"] = quads
        else:
            e["mouths"][int(m.group("k"))] = quads
    for idx, e in out.items():
        if e["base"] is None:
            raise ValueError(f"{fname}: index {idx}: mouth pieces without an expression piece")
        if e["mouths"] and sorted(e["mouths"]) != [1, 2, 3]:
            raise ValueError(f"{fname}: index {idx}: mouth pieces {sorted(e['mouths'])} (need 1,2,3)")
    return out


def scan_character(input_dir, table):
    """Return {(code, rig): (mvl path, atlas path, {index: pieces})} for the character's codes."""
    files = sorted(os.listdir(input_dir))
    rigs = {}
    for code in table.codes:
        for f in files:
            if not (f.startswith(f"{code}_") and f.endswith(".mvl")):
                continue
            m = FILE_RE.match(f)
            if not m:
                raise NameError_(f"{table.tag}: {f}: file name is not <code>_<rig>_.mvl")
            rig = m.group("rig")
            atlas = os.path.join(input_dir, f"{code}_{rig}.webp")
            if not os.path.isfile(atlas):
                raise NameError_(f"{table.tag}: {f}: atlas {os.path.basename(atlas)} missing")
            mvl = os.path.join(input_dir, f)
            rigs[(code, rig)] = (mvl, atlas, group_pieces(mvl, rig))
    if not rigs:
        raise NameError_(f"{table.tag}: no <code>_<rig>_.mvl files for codes {table.codes} in {input_dir}")
    return rigs


class Rig:
    """One source rig with every name resolved."""

    def __init__(self, table, code, rig, exprs, mvl, atlas):
        tag = table.tag
        where = f"{tag} rig {code}_{rig.upper()}"
        sl, ol, fl = rig
        if sl not in SIZE_WORD:
            raise NameError_(f"{where}: size letter {sl!r} unknown (expected one of {sorted(SIZE_WORD)})")
        if fl not in FACING_WORD:
            raise NameError_(f"{where}: facing letter {fl!r} unknown (expected one of {sorted(FACING_WORD)})")
        if ol not in table.outfit:
            raise NameError_(f"{where}: outfit letter {ol!r} is not in [outfit] of {table.path}")
        self.code, self.rig = code, rig
        self.mvl, self.atlas = mvl, atlas
        self.size = SIZE_WORD[sl]
        self.facing = FACING_WORD[fl]
        self.outfit = table.outfit[ol]
        self.view = f"{self.size}_{self.facing}"
        self.exprs = []       # [(name, index, pieces)] in index order
        used = {}
        ov = table.override.get(rig, {})
        for idx in sorted(exprs):
            name = ov.get(idx, table.expression.get(idx))
            if name is None:
                raise NameError_(f"{where}: expression index {idx!r} is not in [expression] "
                                 f"(or [expression_override.{rig}]) of {table.path}")
            if name in used:
                raise NameError_(f"{where}: expression indexes {used[name]!r} and {idx!r} both map to {name!r}")
            used[name] = idx
            self.exprs.append((name, idx, exprs[idx]))
        self.key = (self.size, self.outfit, self.facing)
        self.stem = f"{tag}_{self.size}_{self.outfit}_{self.facing}"
        self.reldir = os.path.join(self.size, self.outfit, self.facing)


def resolve_character(input_dir, table):
    """Validate the table against the rip. Returns the rigs sorted for output. Raises NameError_."""
    tag = table.tag
    names = table.all_names()
    for what, n in names:
        check_word(tag, what, n)
    seen = {}
    for letter, n in table.outfit.items():
        if n in seen:
            raise NameError_(f"{tag}: outfit name {n!r} is used for letters {seen[n]!r} and {letter!r}")
        seen[n] = letter
    outfits = set(table.outfit.values())
    exprs = {n for what, n in names if what == "expression"}
    clash = outfits & exprs
    if clash:
        raise NameError_(f"{tag}: name(s) {sorted(clash)} used as both outfit and expression")
    # a name that also exists in two index slots of the same table is checked per rig in Rig()
    raw = scan_character(input_dir, table)
    rigs = [Rig(table, code, rig, exprs_, mvl, atlas) for (code, rig), (mvl, atlas, exprs_) in sorted(raw.items())]
    by_key = {}
    for r in rigs:
        if r.key in by_key:
            o = by_key[r.key]
            raise NameError_(f"{tag}: rigs {o.code}_{o.rig.upper()} and {r.code}_{r.rig.upper()} both map to "
                             f"{'/'.join(r.key)}")
        by_key[r.key] = r
    for r in rigs:
        for n, _i, _f in r.exprs:
            if n in VIEW_WORDS:
                raise NameError_(f"{tag}: expression name {n!r} (rig {r.code}_{r.rig.upper()}) collides "
                                 f"with a view attribute")
    used_letters = {r.rig[1] for r in rigs}
    unused = sorted(set(table.outfit) - used_letters)
    rigs.sort(key=lambda r: (SIZE_ORDER.index(r.size), list(table.outfit.values()).index(r.outfit),
                             FACING_ORDER.index(r.facing)))
    table.unused_outfits = unused
    return rigs


# ---------------------------------------------------------------- rendering

def _box_union(boxes):
    return (min(b[0] for b in boxes), min(b[1] for b in boxes), max(b[2] for b in boxes), max(b[3] for b in boxes))


def _inside(b, outer):
    return b[0] >= outer[0] and b[1] >= outer[1] and b[2] <= outer[2] and b[3] <= outer[3]


class Piece:
    """One layout piece: its tiles (views into the atlas) and the box of its opaque pixels, MVL coordinates."""

    def __init__(self, label, name, quads, atlas):
        AH, AW = atlas.shape[:2]
        self.name = name
        self.tiles, self.rect, boxes = [], [], []
        for (x, y, w, h, u0, v0, u1, v1) in quads:
            sx, sy = int(round(u0 * AW)), int(round(v0 * AH))
            sw, sh = (u1 - u0) * AW, (v1 - v0) * AH
            if abs(sw - w) > 0.01 or abs(sh - h) > 0.01:
                raise ValueError(f"{label}: piece {name}: src size {sw:.2f}x{sh:.2f} != dst {w}x{h}")
            iw, ih = int(round(w)), int(round(h))
            if abs(w - iw) > 0.01 or abs(h - ih) > 0.01:
                raise ValueError(f"{label}: piece {name}: non-integral quad size {w}x{h}")
            if sx < 0 or sy < 0 or sx + iw > AW or sy + ih > AH:
                raise ValueError(f"{label}: piece {name}: quad source outside atlas")
            tile = atlas[sy:sy + ih, sx:sx + iw]
            self.tiles.append((x, y, iw, ih, tile))
            opaque = tile[..., 3] > 0
            if opaque.any():
                rows, cols = np.nonzero(opaque.any(axis=1))[0], np.nonzero(opaque.any(axis=0))[0]
                boxes.append((x + int(cols[0]), y + int(rows[0]), x + int(cols[-1]) + 1, y + int(rows[-1]) + 1))
                self.rect.append((x, y, x + iw, y + ih))
        self.box = _box_union(boxes) if boxes else None

    def draw(self, region):
        x0, y0, x1, y1 = region
        out = np.zeros((y1 - y0, x1 - x0, 4), np.uint8)
        for x, y, w, h, tile in self.tiles:
            cx0, cy0, cx1, cy1 = max(x, x0), max(y, y0), min(x + w, x1), min(y + h, y1)
            if cx0 < cx1 and cy0 < cy1:
                out[cy0 - y0:cy1 - y0, cx0 - x0:cx1 - x0] = tile[cy0 - y:cy1 - y, cx0 - x:cx1 - x]
        return out


def load_rig(atlas_path, exprs, label):
    """Render one rig. `exprs` is [(name, index, pieces)] as from group_pieces.

    Returns (states, (W, H), (ox, oy), alpha label, info). The canvas is symmetric around the MVL
    origin, which sits at pixel (ox, oy). info["frame"] lists frame-line pixels removed, info["wide"]
    any content outside the figure box.
    """
    atlas, alpha = load_rgba(atlas_path)
    info = {"frame": [], "wide": []}
    items = []      # (expression name, base Piece, [mouth Piece])
    for name, idx, pieces in exprs:
        base = Piece(label, name, pieces["base"], atlas)
        if base.box is None:
            raise ValueError(f"{label} index {idx}: expression piece has no opaque pixel")
        mouths = [Piece(label, f"{name} mouth {k}", pieces["mouths"][k], atlas) for k in sorted(pieces["mouths"])]
        items.append((name, idx, base, mouths))

    boxes = np.array([b.box for _n, _i, b, _m in items])
    median = np.median(boxes, axis=0)
    outlier = ((boxes[:, 0] < median[0] - FRAME_MARGIN) | (boxes[:, 1] < median[1] - FRAME_MARGIN) |
               (boxes[:, 2] > median[2] + FRAME_MARGIN) | (boxes[:, 3] > median[3] + FRAME_MARGIN))
    if outlier.all():
        raise ValueError(f"{label}: every expression reaches past the median box, no reference")
    R = _box_union([tuple(int(v) for v in b) for b, o in zip(boxes, outlier) if not o])
    pieces_all = [p for _n, _i, b, ms in items for p in [b, *ms]]
    U = _box_union([r for p in pieces_all for r in p.rect])

    # (box, image cropped to its opaque pixels) per piece, frame lines removed
    clean = {}
    for _n, _i, b, ms in items:
        for p in [b, *ms]:
            if p.box is None:
                clean[id(p)] = None
                continue
            if _inside(p.box, R):
                img, ref = p.draw(p.box), p.box
            else:
                img, ref = p.draw(U), U
                lines = border_lines(img, ref[1] - R[1], ref[0] - R[0], (R[3] - R[1], R[2] - R[0]))
                lines[R[1] - ref[1]:R[3] - ref[1], R[0] - ref[0]:R[2] - ref[0]] = False
                if lines.any():
                    img[lines] = 0
                    info["frame"].append(f"{p.name}: {int(lines.sum())} frame-line px removed outside the figure")
            ys, xs = np.nonzero(img[..., 3] > 0)
            if not len(ys):
                clean[id(p)] = None
                continue
            y0, y1, x0, x1 = int(ys.min()), int(ys.max()) + 1, int(xs.min()), int(xs.max()) + 1
            clean[id(p)] = ((ref[0] + x0, ref[1] + y0, ref[0] + x1, ref[1] + y1), img[y0:y1, x0:x1])

    C = _box_union([R] + [c[0] for c in clean.values() if c is not None])
    if not _inside(C, R):
        info["wide"].append(f"content outside the figure box: {C} vs {R}")
    half = max(-C[0], C[2])
    W, H = 2 * half, C[3] - C[1]
    origin = (half, -C[1])

    def paste(p):
        out = np.zeros((H, W, 4), np.uint8)
        c = clean[id(p)]
        if c is not None:
            (x0, y0, x1, y1), img = c
            out[y0 - C[1]:y1 - C[1], x0 + half:x1 + half] = img
        return out

    states = []
    for name, idx, b, ms in items:
        base = paste(b)
        if not ms:
            states.append(State(name, base, []))
            continue
        empty = [clean[id(m)] is None for m in ms]
        if all(empty):
            states.append(State(name, base, []))
            continue
        if any(empty):
            raise ValueError(f"{label} index {idx}: mouth pieces partly empty")
        mouths = [paste(m) for m in ms]
        region = np.zeros((H, W), bool)
        for m in mouths:
            region |= m[..., 3] > 0
        states.append(State(name, base, mouths, [dark_count(composite(base, m), region) for m in mouths]))
    return states, (W, H), origin, alpha, info


def save_webp(arr, path):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    Image.fromarray(arr, "RGBA").save(path, "WEBP", **WEBP)


def save_png(arr, path):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    Image.fromarray(arr, "RGBA").save(path, compress_level=1)


def process_rig(job):
    """Worker: split, write and verify one rig. Returns a plain dict. Raises ValueError when inexact."""
    states, canvas, origin, alpha, info = load_rig(job["atlas"], job["exprs"], job["label"])
    poses, bodies, faces = split_poses(states)
    pose_of = {j: pi for pi, (idxs, _r, _m) in enumerate(poses) for j in idxs}
    multi = len(poses) > 1
    stem, rdir = job["stem"], job["dir"]

    body_files = [f"{stem}_body_p{pi + 1}.webp" if multi else f"{stem}_body.webp" for pi in range(len(bodies))]
    for fn, body in zip(body_files, bodies):
        save_webp(body, os.path.join(rdir, fn))
    exprs = []
    for j, s in enumerate(states):
        e = {"name": s.name, "pose": pose_of[j], "face": None, "mouths": []}
        if (faces[j][..., 3] > 0).any():
            e["face"] = f"{s.name}/{stem}_{s.name}_face.webp"
            save_webp(faces[j], os.path.join(rdir, e["face"]))
        for k, m in enumerate(s.mouths):
            fn = f"{s.name}/{stem}_{s.name}_mouth{k + 1}.webp"
            e["mouths"].append(fn)
            save_webp(m, os.path.join(rdir, fn))
        if job["check"]:
            save_png(s.full(0), os.path.join(job["check"], f"{stem}_{s.name}.png"))
        exprs.append(e)

    # exactness, from the files on disk
    body_img = [load_layer(os.path.join(rdir, fn)) for fn in body_files]
    ok = total = 0
    for j, (s, e) in enumerate(zip(states, exprs)):
        base = body_img[e["pose"]]
        if e["face"]:
            base = composite(base, load_layer(os.path.join(rdir, e["face"])))
        mouths = [load_layer(os.path.join(rdir, fn)) for fn in e["mouths"]]
        for k in range(len(mouths) or 1):
            got = composite(base, mouths[k]) if mouths else base
            ref = s.full(k)
            total += 1
            if not np.array_equal(got, ref):
                diff = int((got != ref).any(axis=-1).sum())
                raise ValueError(f"{job['label']}: not exact: {s.name} frame {k}, {diff} px differ")
            ok += 1

    flags = []
    for s in states:
        d = s.darks
        if d is not None and not (d[0] < d[1] < d[2]):
            flags.append(f"{s.name}: mouth dark px closed/half/open = {d[0]}/{d[1]}/{d[2]}, not closed<half<open")
    size = 0
    for root, _d, files in os.walk(rdir):
        size += sum(os.path.getsize(os.path.join(root, f)) for f in files)
    return {"canvas": canvas, "alpha": alpha, "bodies": body_files, "exprs": exprs, "poses": len(poses),
            "exact": (ok, total), "flags": flags, "bytes": size,
            "pose_expr": [[states[j].name for j in idxs] for idxs, _r, _m in poses], "info": info,
            "origin": origin}


# ---------------------------------------------------------------- rpy

def when_expr(*terms):
    return " and ".join(terms)


def make_named_rpy(table, rigs, results, prefix):
    tag = table.tag
    P = f"{prefix}/{tag}"
    outfits = [n for n in dict.fromkeys(table.outfit.values()) if any(r.outfit == n for r in rigs)]
    views = [f"{s}_{f}" for s in SIZE_ORDER for f in FACING_ORDER if any(r.view == f"{s}_{f}" for r in rigs)]
    present = dict.fromkeys(n for r in rigs for n, _i, _f in r.exprs)
    order = list(dict.fromkeys(list(table.expression.values()) +
                               [n for m in table.override.values() for n in m.values()]))
    expressions = [n for n in order if n in present]

    # defaults: the mid (else first) size, facing centre (else first), first outfit and expression there
    pref = [r for r in rigs if r.size == "mid"] or rigs
    pref = [r for r in pref if r.facing == "center"] or pref
    d_rig = min(pref, key=lambda r: outfits.index(r.outfit))
    d_expr = next(n for n in expressions if n in {n for n, _i, _f in d_rig.exprs})

    L = [f"# Generated by extras/scripts/mvl_split.py from {os.path.relpath(table.path)}. Rerun the script, do not edit.",
         f"# Speaker: define x = Character(\"Name\", image=\"{tag}\")",
         f"# Show:    show {tag} {d_rig.outfit} {d_rig.view} {d_expr}",
         f"#          show {tag} <expression>     (only the expression changes)",
         f"#          show {tag} <view>           (only size and facing change)",
         "# Outfit -> views present:"]
    for o in outfits:
        L.append(f"#   {o}: " + " ".join(v for v in views if any(r.outfit == o and r.view == v for r in rigs)))
    L.append("# Expressions: " + " ".join(expressions))
    L.append("")
    L.append(f"layeredimage {tag}:")
    L.append("    xanchor 0.5")
    L.append("    yanchor 1.0")
    # Composite the layers into one picture before scaling (KanFlatten in game/kan_sprites.rpy).
    L.append("    at KanFlatten")
    L.append("")
    layers = 0

    def group(name, names, default):
        L.append(f"    group {name}:")
        for n in names:
            L.append(f"        attribute {n}{' default' if n == default else ''} null")

    group("outfit", outfits, d_rig.outfit)
    group("view", views, d_rig.view)
    group("expression", expressions, d_expr)
    L.append("    attribute speaking null")

    for r, res in zip(rigs, results):
        L.append("")
        L.append(f"    # {r.size} {r.outfit} {r.facing}  ({r.code}_{r.rig.upper()}, {res['canvas'][0]}x{res['canvas'][1]})")
        base = (r.outfit, r.view)
        rp = f"{P}/{r.reldir.replace(os.sep, '/')}"
        for pi, fn in enumerate(res["bodies"]):
            L.append("    always:")
            L.append(f'        "{rp}/{fn}"')
            if len(res["bodies"]) > 1:
                who = " or ".join(res["pose_expr"][pi])
                L.append(f"        when {when_expr(*base, '(' + who + ')')}")
            else:
                L.append(f"        when {when_expr(*base)}")
            layers += 1
        for e in res["exprs"]:
            cond = (*base, e["name"])
            if e["face"]:
                L.append("    always:")
                L.append(f'        "{rp}/{e["face"]}"')
                L.append(f"        when {when_expr(*cond)}")
                layers += 1
            if e["mouths"]:
                m = [f'"{rp}/{fn}"' for fn in e["mouths"]]
                L.append("    always:")
                L.append(f"        {m[0]}")
                L.append(f"        when {when_expr(*cond, 'not speaking')}")
                L.append("    always:")
                L.append(f"        KanLips({', '.join(m)})")
                L.append(f"        when {when_expr(*cond, 'speaking')}")
                layers += 2
    return "\n".join(L) + "\n", layers


def default_prefix(out_dir):
    parts = os.path.realpath(out_dir).split(os.sep)
    for i in range(len(parts) - 1, -1, -1):
        if parts[i] == "game":
            return "/".join(parts[i + 1:])
    return "images/chara"


def run_character(table, rigs, args, pool):
    tag = table.tag
    out_char = os.path.join(args.output_dir, tag)
    for sz in SIZE_WORD.values():
        shutil.rmtree(os.path.join(out_char, sz), ignore_errors=True)
    rpy_path = os.path.join(out_char, f"{tag}.rpy")
    if os.path.exists(rpy_path):
        os.remove(rpy_path)
    prefix = args.image_prefix.rstrip("/") if args.image_prefix else default_prefix(args.output_dir)
    futs = []
    for r in rigs:
        job = {"label": f"{tag} {r.code}_{r.rig.upper()}", "exprs": r.exprs, "atlas": r.atlas, "stem": r.stem,
               "dir": os.path.join(out_char, r.reldir),
               "check": os.path.join(args.check_dir, tag, r.reldir) if args.check_dir else None}
        futs.append(pool.submit(process_rig, job))
    results, errors = [], []
    for f in futs:
        try:
            results.append(f.result())
        except (ValueError, OSError) as e:
            errors.append(str(e))
    if errors:
        raise ValueError("; ".join(errors))
    text, layers = make_named_rpy(table, rigs, results, prefix)
    with open(rpy_path, "w", encoding="utf-8") as f:
        f.write(text)
    ok = sum(r["exact"][0] for r in results)
    total = sum(r["exact"][1] for r in results)
    nexpr = len({n for r in rigs for n, _i, _f in r.exprs})
    sizes = ",".join(s for s in SIZE_ORDER if any(r.size == s for r in rigs))
    bodies = sum(len(r["bodies"]) for r in results)
    files = sum(len(r["bodies"]) + sum((1 if e["face"] else 0) + len(e["mouths"]) for e in r["exprs"])
                for r in results)
    mb = sum(r["bytes"] for r in results) / 1e6
    alpha = sorted({r["alpha"] for r in results})
    line = (f"{tag}  rigs {len(rigs)}  sizes {sizes}  outfits {len({r.outfit for r in rigs})}  "
            f"expressions {nexpr}  bodies {bodies}  layers {layers}  files {files}  webp {mb:.1f} MB  "
            f"alpha {alpha[0] if len(alpha) == 1 else 'mixed(' + ','.join(alpha) + ')'}  exact {ok}/{total}")
    infos = {k: [(r, t) for r, res in zip(rigs, results) for t in res["info"][k]] for k in ("frame", "wide")}
    line += f"  frame-lines {len(infos['frame'])}  wide {len(infos['wide'])}"
    flags = [f"  {k} {tag} {r.size}/{r.outfit}/{r.facing}: {t}" for k, v in infos.items() for r, t in v]
    flags += [f"  flag {tag} {r.size}/{r.outfit}/{r.facing}: {fl}" for r, res in zip(rigs, results)
              for fl in res["flags"]]
    notes = []
    if table.unused_outfits:
        notes.append(f"  note {tag}: outfit letter(s) {table.unused_outfits} in the table have no sprites")
    return line, flags + notes


def run_named(args):
    names_dir = args.names
    if not os.path.isdir(names_dir):
        print(f"FAIL {names_dir}: name table directory does not exist")
        return 1
    tables, failed = {}, 0
    for f in sorted(os.listdir(names_dir)):
        if f.endswith(".toml"):
            try:
                t = Table(os.path.join(names_dir, f))
                tables[t.tag] = t
            except NameError_ as e:
                print(f"FAIL {e}", flush=True)
                failed += 1
    if args.only:
        for w in args.only:
            if w not in tables:
                print(f"FAIL {w}: no name table {os.path.join(names_dir, w + '.toml')}")
                failed += 1
        if failed:
            print(f"done: 0 ok, {failed} failed")
            return 1
        tables = {k: v for k, v in tables.items() if k in args.only}
    else:
        covered = {c for t in tables.values() for c in t.codes}
        for code in sorted({f[:3] for f in os.listdir(args.input_dir) if f.endswith("_.mvl")} - covered):
            print(f"FAIL {code}: rip code has no name table in {names_dir} (no eNN fallback)")
            failed += 1

    os.makedirs(args.output_dir, exist_ok=True)
    ok = 0
    with cf.ProcessPoolExecutor(max_workers=args.jobs) as pool:
        for tag in sorted(tables):
            table = tables[tag]
            try:
                rigs = resolve_character(args.input_dir, table)
                line, extra = run_character(table, rigs, args, pool)
            except (NameError_, ValueError, OSError) as e:
                print(f"FAIL {tag}: {e}", flush=True)
                failed += 1
                continue
            print(line, flush=True)
            for x in extra:
                print(x, flush=True)
            ok += 1
    print(f"done: {ok} ok, {failed} failed")
    return 1 if failed else 0


# ================================================================ MVL layout

def parse_mvl(path):
    """Return list of (name, [(x, y, w, h, sx_f, sy_f)]) ; src in normalized uv (u_min, v_min, u_max, v_max)."""
    fname = os.path.basename(path)
    with open(path, "rb") as f:
        d = f.read()
    if d[:4] != b"MVL1":
        raise ValueError(f"{fname}: wrong magic {d[:4]!r}")
    (n,) = struct.unpack_from("<I", d, 4)
    pieces = []
    for i in range(n):
        o = 0x60 + i * 0x40
        w, h, k8, kc, vc, vo, ic, io = struct.unpack_from("<8I", d, o)
        name = d[o + 0x20:o + 0x40].split(b"\0")[0].decode("ascii")
        if ic % 6:
            raise ValueError(f"{fname}: piece {name}: index count {ic} not a multiple of 6")
        verts = struct.unpack_from(f"<{vc * 5}f", d, vo)
        idx = struct.unpack_from(f"<{ic}H", d, io)
        quads = []
        for q in range(0, ic, 6):
            grp = idx[q:q + 6]
            uniq = sorted(set(grp))
            if len(uniq) != 4:
                raise ValueError(f"{fname}: piece {name}: quad has {len(uniq)} unique vertices")
            vs = [verts[j * 5:j * 5 + 5] for j in uniq]
            if any(v[2] != 0 for v in vs):
                raise ValueError(f"{fname}: piece {name}: z != 0")
            xs = [v[0] for v in vs]
            ys = [v[1] for v in vs]
            us = [v[3] for v in vs]
            vv = [v[4] for v in vs]
            x0, y0 = min(xs), min(ys)
            if abs(x0 - round(x0)) > 0.01 or abs(y0 - round(y0)) > 0.01:
                raise ValueError(f"{fname}: piece {name}: non-integral quad position ({x0}, {y0})")
            quads.append((int(round(x0)), int(round(y0)), max(xs) - x0, max(ys) - y0,
                          min(us), min(vv), max(us), max(vv)))
        pieces.append((name, quads))
    return pieces


# ---------------------------------------------------------------- main

def main(argv=None):
    here = os.path.dirname(os.path.abspath(__file__))
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("input_dir")
    ap.add_argument("output_dir")
    ap.add_argument("--names", default=os.path.join(here, "names"), metavar="DIR",
                    help="name tables, one <tag>.toml per character (default: names/ next to this script)")
    ap.add_argument("--only", nargs="+", metavar="NAME", help="character tags to run")
    ap.add_argument("--image-prefix", help="path of <output_dir> as seen from game/ (default: derived, "
                                           "else images/chara)")
    ap.add_argument("--check-dir", metavar="DIR",
                    help="also write the full reference composites (idle frame, PNG) here; keep it outside "
                         "the shipped tree")
    ap.add_argument("--jobs", type=int, default=min(os.cpu_count() or 1, 6), help="parallel rigs (default 6)")
    args = ap.parse_args(argv)

    if not os.path.isdir(args.input_dir):
        print(f"FAIL {args.input_dir}: not a directory")
        return 1
    return run_named(args)


if __name__ == "__main__":
    sys.exit(main())
