#!/usr/bin/env python3
"""Emit mouth cues for the voice files used by a Ren'Py scene.

    python3 extras/scripts/kan_lip_cues.py game/story/ch00/common_01 \
        > game/lip_cues/ch00_common_01.json

The argument is a scene file or a scene folder (every .rpy inside). Requires ffmpeg. Audio files are only read; output is JSON on stdout: per voice file, the 1/60 s frames at
which the mouth starts and stops moving. The mouth shapes themselves are one fixed cycle, KAN_LIP_CYCLE in
game/kan_sprites.rpy, as in the original game.
"""

import array
import json
import math
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SAMPLE_RATE = 12000
SAMPLES_PER_FRAME = 200  # 1/60 s, matches the lookup in game/kan_sprites.rpy
# Fitted to the original game's mouths in gameplay footage.
SILENCE = 0.12           # silent: under this share of the clip's loud level (90th percentile)
LEAD = 8                 # frames the mouth starts ahead of a sound
TRAIL = 2                # frames it keeps moving after one
MIN_PAUSE = 9            # shorter pauses do not close it
VOICE = re.compile(r'^\s*voice "(audio/voice/[^"]+\.ogg)"\s*$', re.M)


def mouth_cues(path):
    """[start, stop, start, stop, ...]: the frames between which the mouth moves."""
    pcm = subprocess.run(
        ['ffmpeg', '-nostdin', '-v', 'error', '-i', str(path),
         '-ac', '1', '-ar', str(SAMPLE_RATE), '-f', 's16le', '-'],
        check=True, capture_output=True,
    ).stdout
    samples = array.array('h')
    samples.frombytes(pcm)
    if sys.byteorder != 'little':
        samples.byteswap()
    half = SAMPLES_PER_FRAME // 2
    power = [sum(v * v for v in samples[i:i + half]) for i in range(0, len(samples), half)]
    frames = (len(samples) + SAMPLES_PER_FRAME - 1) // SAMPLES_PER_FRAME
    # Loudness over two frames, centred on each one.
    loudness = [math.sqrt(sum(power[max(0, 2 * i - 1):2 * i + 3]) / (2 * SAMPLES_PER_FRAME)) for i in range(frames)]
    if not loudness:
        return []
    threshold = sorted(loudness)[int((frames - 1) * 0.9)] * SILENCE

    spans = []
    for i, value in enumerate(loudness):
        if value <= threshold:
            continue
        start, stop = max(0, i - LEAD), min(frames, max(0, i + TRAIL + 1))
        if spans and start - spans[-1] < MIN_PAUSE:
            spans[-1] = max(spans[-1], stop)
        else:
            spans += [start, stop]
    return spans


def scene_cues(scene):
    files = sorted(scene.glob('*.rpy')) if scene.is_dir() else [scene]
    names = sorted({n for f in files for n in VOICE.findall(f.read_text(encoding='utf-8'))})
    if not names:
        raise ValueError(f'no voice statements in {scene}')
    result = {}
    for name in names:
        path = ROOT / 'game' / name
        if not path.is_file():
            raise FileNotFoundError(path)
        result[name] = mouth_cues(path)
    return result


if __name__ == '__main__':
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    print(json.dumps(scene_cues(Path(sys.argv[1])), separators=(',', ':')))
