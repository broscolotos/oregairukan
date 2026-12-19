#!/usr/bin/env python3
"""Split MAGES .mvl + .png atlas pairs (or composed full PNGs) into Ren'Py layeredimage parts.

Usage: mvl_split.py <input_dir> <output_dir> [--only NAME ...] [--image-prefix PREFIX]

Per character, on one canvas: body layer(s) per pose, per-expression face layers, mouth frame
layers, a generated <name>.rpy, and (under <output_dir>/_check) idle full reference composites.
Every run proves body + face + mouth == the reference full image, pixel for pixel.
"""
import argparse
import os
import re
import struct
import sys

import numpy as np
from PIL import Image

FULL_RE = re.compile(r"^(?P<stem>[A-Za-z]{3}_[A-Za-z]+?)(?P<expr>\d{2})(?:L(?P<frame>\d))?\.png$")
MOUTH_RE = re.compile(r"^(?P<state>.+)(?P<letter>[A-Za-z])(?P<k>\d)$")
TAG_RE = re.compile(r"^([a-z0-9]+)_([a-z0-9_]+)$")

KAN_SPRITES_RPY = '''define config.speaking_attribute = "speaking"

init -10 python:
    KAN_LIP_CYCLE = (0, 1, 2, 1)

    def kan_lipflap(st, at, frames, delay=0.08):
        if renpy.music.is_playing("voice"):
            return frames[KAN_LIP_CYCLE[int(st / delay) % 4]], delay
        return frames[0], 0.05

    def KanLips(*paths):
        return DynamicDisplayable(kan_lipflap, [renpy.displayable(p) for p in paths])
'''


# ---------------------------------------------------------------- data

class State:
    def __init__(self, name, base, mouths):
        self.name = name
        self.base = base        # H x W x 4 uint8, no mouth
        self.mouths = mouths    # list of H x W x 4 uint8, [] or 3 frames

    def full(self, k):
        if not self.mouths:
            return self.base
        return composite(self.base, self.mouths[k])


class Character:
    def __init__(self, name, rel_dir, states, canvas, origin, alpha):
        self.name = name
        self.rel_dir = rel_dir
        self.states = states
        self.canvas = canvas    # (W, H)
        self.origin = origin    # (x, y) or None
        self.alpha = alpha
        self.source = ""


def composite(a, b):
    out = Image.alpha_composite(Image.fromarray(a, "RGBA"), Image.fromarray(b, "RGBA"))
    return np.array(out)


# ---------------------------------------------------------------- alpha

def load_rgba(path):
    """Load a PNG as straight-alpha RGBA uint8 with rgb = 0 where a == 0. Returns (array, label)."""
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


def merge_labels(labels):
    labels = sorted(set(labels))
    return labels[0] if len(labels) == 1 else "mixed(" + ",".join(labels) + ")"


# ---------------------------------------------------------------- MVL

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


def sanitize_state(piece_name, char_name, index):
    s = piece_name.lower()
    if s.startswith(char_name):
        s = s[len(char_name):]
    s = s.strip("_")
    s = re.sub(r"[^a-z0-9_]", "_", s)
    if not s:
        s = f"s{index}"
    elif s[0].isdigit():
        s = "e" + s
    return s


def build_mvl(name, mvl_path, png_path, rel_dir):
    fname = os.path.basename(mvl_path)
    pieces = parse_mvl(mvl_path)
    names = [p[0] for p in pieces]
    nameset = set(names)
    mouth_of = {}     # state piece name -> {k: quads}
    state_names = []
    quads_of = dict(pieces)
    for pn in names:
        m = MOUTH_RE.match(pn)
        if m and m.group("state") in nameset:
            if m.group("letter") != "L":
                raise ValueError(f"{fname}: piece {pn}: unknown overlay letter {m.group('letter')!r}")
            mouth_of.setdefault(m.group("state"), {})[int(m.group("k"))] = quads_of[pn]
        else:
            state_names.append(pn)
    if not state_names:
        raise ValueError(f"{fname}: no states")

    atlas, label = load_rgba(png_path)
    AH, AW = atlas.shape[:2]

    allq = [q for _, qs in pieces for q in qs]
    if not allq:
        raise ValueError(f"{fname}: no quads")
    X0 = min(q[0] for q in allq)
    Y0 = min(q[1] for q in allq)
    X1 = max(int(round(q[0] + q[2])) for q in allq)
    Y1 = max(int(round(q[1] + q[3])) for q in allq)
    half = max(-X0, X1)
    cw, ch = 2 * half, Y1 - Y0

    def render(quads, piece):
        canvas = np.zeros((ch, cw, 4), np.uint8)
        for (x, y, w, h, u0, v0, u1, v1) in quads:
            sx, sy = int(round(u0 * AW)), int(round(v0 * AH))
            sw, sh = (u1 - u0) * AW, (v1 - v0) * AH
            if abs(sw - w) > 0.01 or abs(sh - h) > 0.01:
                raise ValueError(f"{fname}: piece {piece}: src size {sw:.2f}x{sh:.2f} != dst {w}x{h}")
            iw, ih = int(round(w)), int(round(h))
            if abs(w - iw) > 0.01 or abs(h - ih) > 0.01:
                raise ValueError(f"{fname}: piece {piece}: non-integral quad size {w}x{h}")
            if sx < 0 or sy < 0 or sx + iw > AW or sy + ih > AH:
                raise ValueError(f"{fname}: piece {piece}: quad source outside atlas")
            canvas[y - Y0:y - Y0 + ih, x + half:x + half + iw] = atlas[sy:sy + ih, sx:sx + iw]
        return canvas

    states, seen = [], set()
    for i, pn in enumerate(state_names):
        sname = sanitize_state(pn, name, i)
        if sname in seen:
            raise ValueError(f"{fname}: duplicate state name {sname}")
        seen.add(sname)
        mouths = []
        ml = mouth_of.get(pn, {})
        if ml:
            if sorted(ml) != [1, 2, 3]:
                raise ValueError(f"{fname}: state {pn}: mouth frames {sorted(ml)} (need 1,2,3)")
            mouths = [render(ml[k], f"{pn}L{k}") for k in (1, 2, 3)]
        states.append(State(sname, render(quads_of[pn], pn), mouths))
    ch_ = Character(name, rel_dir, states, (cw, ch), (half, -Y0), label)
    ch_.source = os.path.basename(mvl_path)
    return ch_


# ---------------------------------------------------------------- full PNG

def build_full(name, groups, rel_dir):
    """groups: {expr: {frame|None: path}}"""
    states, labels, size = [], [], None
    seen = set()
    for i, expr in enumerate(sorted(groups)):
        frames = groups[expr]
        keys = set(frames)
        if keys != {None} and keys != {0, 1, 2}:
            raise ValueError(f"{name} {expr}: mouth frames {sorted(k for k in keys if k is not None)} "
                             f"(need none or 0,1,2)")
        imgs = {}
        for k, p in frames.items():
            arr, lab = load_rgba(p)
            labels.append(lab)
            if size is None:
                size = arr.shape[:2]
            elif arr.shape[:2] != size:
                raise ValueError(f"size mismatch: {os.path.basename(p)} {arr.shape[1]}x{arr.shape[0]} "
                                 f"vs {size[1]}x{size[0]}")
            imgs[k] = arr
        sname = "e" + expr
        if sname in seen:
            raise ValueError(f"duplicate state name {sname}")
        seen.add(sname)
        if None in imgs:
            states.append(State(sname, imgs[None], []))
        else:
            f0, f1, f2 = imgs[0], imgs[1], imgs[2]
            region = (f0 != f1).any(axis=-1) | (f0 != f2).any(axis=-1)
            base = f0.copy()
            base[region] = 0
            mouths = []
            for f in (f0, f1, f2):
                m = np.zeros_like(f)
                m[region] = f[region]
                mouths.append(m)
            states.append(State(sname, base, mouths))
    ch_ = Character(name, rel_dir, states, (size[1], size[0]), None, merge_labels(labels))
    ch_.source = "full PNGs"
    return ch_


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


# ---------------------------------------------------------------- output

def save_png(arr, path):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    Image.fromarray(arr, "RGBA").save(path)


def image_names(name):
    m = TAG_RE.match(name)
    if m:
        return m.group(1), f"{m.group(1)} {m.group(2)}"
    return name, name


def make_rpy(ch, prefix, poses, face_written, source):
    n = ch.name
    tag, image = image_names(n)
    P = prefix
    L = [f"# Generated by mvl_split.py from {source}. Rerun the script instead of editing.",
         f'# Speaker: define x = Character("Name", image="{tag}"). Show: show {image} {ch.states[0].name}',
         ""]
    for s in ch.states:
        if s.mouths:
            files = ", ".join(f'"{P}/{n}_mouth_{s.name}_{k}.png"' for k in (1, 2, 3))
            L.append(f"image {n}_lips_{s.name} = KanLips({files})")
    if any(s.mouths for s in ch.states):
        L.append("")
    L.append(f"layeredimage {image}:")
    multi = len(poses) > 1
    for pi, (idxs, _rep, _mask) in enumerate(poses):
        fn = f"{n}_body_p{pi + 1}.png" if multi else f"{n}_body.png"
        L.append("    always:")
        L.append(f'        "{P}/{fn}"')
        if multi:
            if pi == 0:
                others = [ch.states[j].name for j in range(len(ch.states)) if j not in idxs]
                L.append(f"        when not ({' or '.join(others)})")
            else:
                L.append(f"        when {' or '.join(ch.states[j].name for j in idxs)}")
    L.append("")
    L.append("    group face:")
    for i, s in enumerate(ch.states):
        dflt = " default" if i == 0 else ""
        if face_written[i]:
            L.append(f"        attribute {s.name}{dflt}:")
            L.append(f'            "{P}/{n}_face_{s.name}.png"')
        else:
            L.append(f"        attribute {s.name}{dflt} null")
    L.append("")
    L.append("    group lips:")
    L.append("        attribute speaking null")
    for s in ch.states:
        if s.mouths:
            L.append("")
            L.append("    always:")
            L.append(f'        "{P}/{n}_mouth_{s.name}_1.png"')
            L.append(f"        when {s.name} and not speaking")
            L.append("    always:")
            L.append(f'        "{n}_lips_{s.name}"')
            L.append(f"        when {s.name} and speaking")
    return "\n".join(L) + "\n"


def default_prefix(char_dir, name):
    p = os.path.realpath(char_dir)
    parts = p.split(os.sep)
    for i in range(len(parts) - 1, -1, -1):
        if parts[i] == "game":
            return "/".join(parts[i + 1:])
    return f"images/chara/{name}"


def process(ch, out_root, prefix_arg):
    char_dir = os.path.join(out_root, ch.rel_dir, ch.name) if ch.rel_dir != "." else os.path.join(out_root, ch.name)
    check_dir = os.path.join(out_root, "_check", ch.rel_dir, ch.name)
    prefix = (prefix_arg.rstrip("/") if prefix_arg else default_prefix(char_dir, ch.name))
    n = ch.name

    poses = cluster_poses(ch.states)
    multi = len(poses) > 1
    bodies, faces = [], [None] * len(ch.states)
    for pi, (idxs, rep, S) in enumerate(poses):
        rb = ch.states[rep].base
        body = np.zeros_like(rb)
        body[S] = rb[S]
        bodies.append(body)
        for j in idxs:
            b = ch.states[j].base
            face = np.zeros_like(b)
            face[~S] = b[~S]
            faces[j] = face

    # exactness self-check
    pose_of = {j: pi for pi, (idxs, _, _) in enumerate(poses) for j in idxs}
    total = ok = 0
    for j, s in enumerate(ch.states):
        base = composite(bodies[pose_of[j]], faces[j])
        for k in range(len(s.mouths) or 1):
            got = composite(base, s.mouths[k]) if s.mouths else base
            ref = s.full(k)
            total += 1
            if not np.array_equal(got, ref):
                diff = int((got != ref).any(axis=-1).sum())
                raise ValueError(f"not exact: {s.name} frame {k}, {diff} px differ")
            ok += 1

    # write
    face_written = []
    for pi, body in enumerate(bodies):
        save_png(body, os.path.join(char_dir, f"{n}_body_p{pi + 1}.png" if multi else f"{n}_body.png"))
    for j, s in enumerate(ch.states):
        has = bool((faces[j][..., 3] > 0).any())
        face_written.append(has)
        if has:
            save_png(faces[j], os.path.join(char_dir, f"{n}_face_{s.name}.png"))
        for k, m in enumerate(s.mouths):
            save_png(m, os.path.join(char_dir, f"{n}_mouth_{s.name}_{k + 1}.png"))
        save_png(s.full(0), os.path.join(check_dir, f"{n}_full_{s.name}.png"))
    with open(os.path.join(char_dir, f"{n}.rpy"), "w", encoding="utf-8") as f:
        f.write(make_rpy(ch, prefix, poses, face_written, ch.source))

    pose_txt = ", ".join(f"p{i + 1}: " + " ".join(ch.states[j].name for j in idxs)
                         for i, (idxs, _, _) in enumerate(poses))
    origin = f"({ch.origin[0]},{ch.origin[1]})" if ch.origin else "-"
    mouth_m = max((len(s.mouths) for s in ch.states), default=0)
    return (f"{n}  canvas {ch.canvas[0]}x{ch.canvas[1]}  origin {origin}  alpha {ch.alpha}  "
            f"states {len(ch.states)}  poses {len(poses)} ({pose_txt})  expressions {len(ch.states)}  "
            f"mouth frames {mouth_m}  exact {ok}/{total}")


# ---------------------------------------------------------------- discovery

def discover(input_dir):
    """Yield (name, rel_dir, kind, payload)."""
    jobs = []
    for root, dirs, files in os.walk(input_dir):
        dirs.sort()
        files.sort()
        rel = os.path.relpath(root, input_dir)
        lower = {f.lower(): f for f in files}
        mvls = [f for f in files if f.lower().endswith(".mvl")]
        if mvls:
            for f in mvls:
                stem = f[:-4]
                base = stem[:-1] if stem.endswith("_") else stem
                png = lower.get(base.lower() + ".png")
                jobs.append((base.lower(), rel, "mvl", (os.path.join(root, f),
                                                       os.path.join(root, png) if png else None, base)))
        else:
            groups = {}
            for f in files:
                m = FULL_RE.match(f)
                if not m:
                    continue
                frame = None if m.group("frame") is None else int(m.group("frame"))
                key = m.group("stem").lower()
                groups.setdefault(key, {}).setdefault(m.group("expr"), {})[frame] = os.path.join(root, f)
            for key in sorted(groups):
                jobs.append((key, rel, "full", groups[key]))
    return jobs


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("input_dir")
    ap.add_argument("output_dir")
    ap.add_argument("--only", nargs="+", metavar="NAME")
    ap.add_argument("--image-prefix")
    args = ap.parse_args(argv)

    if not os.path.isdir(args.input_dir):
        print(f"FAIL {args.input_dir}: not a directory")
        return 1
    jobs = discover(args.input_dir)
    failed = ok = 0
    if args.only:
        wanted = [o.lower() for o in args.only]
        have = {j[0] for j in jobs}
        for w in wanted:
            if w not in have:
                print(f"FAIL {w}: not found")
                failed += 1
        if failed:
            print(f"done: 0 ok, {failed} failed")
            return 1
        jobs = [j for j in jobs if j[0] in wanted]

    os.makedirs(args.output_dir, exist_ok=True)
    with open(os.path.join(args.output_dir, "kan_sprites.rpy"), "w", encoding="utf-8") as f:
        f.write(KAN_SPRITES_RPY)

    for name, rel, kind, payload in jobs:
        try:
            if kind == "mvl":
                mvl, png, base = payload
                if png is None:
                    raise ValueError(f"missing {base}.png")
                ch = build_mvl(name, mvl, png, rel)
            else:
                ch = build_full(name, payload, rel)
            print(process(ch, args.output_dir, args.image_prefix), flush=True)
            ok += 1
        except (ValueError, OSError) as e:
            print(f"FAIL {name}: {e}", flush=True)
            failed += 1
    print(f"done: {ok} ok, {failed} failed")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
