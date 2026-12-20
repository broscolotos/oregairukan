#!/usr/bin/env python3
"""Emit 50 ms mouth cues for the voice files used by a Ren'Py scene.

    python3 extras/scripts/kan_lip_cues.py game/story/ch00/common_01 \
        > game/lip_cues/ch00_common_01.json

The argument is a scene file or a scene folder (every .rpy inside). Requires ffmpeg. Audio files are only read; output is JSON on stdout. Mouth levels:
0 closed, 1 half-open, 2 open. This is amplitude-based speech gating, not phoneme alignment.
"""

import array
import json
import math
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SAMPLE_RATE = 8000
SAMPLES_PER_CUE = 400  # 50 ms
VOICE = re.compile(r'^\s*voice "(audio/voice/[^"]+\.ogg)"\s*$', re.M)


def mouth_cues(path):
    pcm = subprocess.run(
        ['ffmpeg', '-nostdin', '-v', 'error', '-i', str(path),
         '-ac', '1', '-ar', str(SAMPLE_RATE), '-f', 's16le', '-'],
        check=True, capture_output=True,
    ).stdout
    samples = array.array('h')
    samples.frombytes(pcm)
    if sys.byteorder != 'little':
        samples.byteswap()
    energy = [math.sqrt(sum(v * v for v in samples[i:i + SAMPLES_PER_CUE]) /
                        min(SAMPLES_PER_CUE, len(samples) - i)) / 32768
              for i in range(0, len(samples), SAMPLES_PER_CUE)]
    if not energy:
        return [[0, 0]]

    # Smooth across adjacent windows. Per-clip 90th percentile adapts to recording level;
    # absolute floors keep codec noise from opening the mouth during pauses.
    smooth = [(energy[max(0, i - 1)] + 2 * x + energy[min(len(energy) - 1, i + 1)]) / 4
              for i, x in enumerate(energy)]
    reference = sorted(smooth)[int((len(smooth) - 1) * 0.9)]
    quiet = max(0.012, reference * 0.18)
    loud = max(0.055, reference * 0.65)
    cues = [[0, 0]]
    loud_run = 0
    for i, value in enumerate(smooth):
        if value >= loud:
            loud_run += 1
            level = 2 if loud_run <= 2 else 1  # never freeze fully open on a long vowel
        else:
            loud_run = 0
            level = 1 if value >= quiet else 0
        if level != cues[-1][1]:
            if cues[-1][0] == i:
                cues[-1][1] = level
            else:
                cues.append([i, level])
    if cues[-1][1]:
        cues.append([len(smooth), 0])
    return cues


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
