# Support for the generated character sprites (game/images/chara/<tag>/<tag>.rpy, made by
# extras/scripts/mvl_split.py). Needs no other file.

# Ren'Py adds this attribute to a character's image tag while that character speaks and removes
# it when the line is dismissed. Every generated layeredimage declares it. Character(image=...)
# must use the same tag as the image.
define config.speaking_attribute = "speaking"

init -10 python:
    # Lip flap: closed, half, open, half, repeat. Each frame is held for KAN_LIP_HOLD seconds, so
    # the cycle takes 4 * KAN_LIP_HOLD. Mouth frames are numbered 0 closed, 1 half, 2 open.
    # The original game's timing is not in the rip. If it turns up, change only these two lines.
    KAN_LIP_HOLD = 0.1
    KAN_LIP_CYCLE = (0, 1, 2, 1)

    def kan_lipflap(st, at, frames):
        # Closed unless a voice clip is playing. When it is not, look again soon.
        if not renpy.music.is_playing("voice"):
            return frames[0], 0.05
        n = int(st / KAN_LIP_HOLD)
        # Wake at the next frame boundary (plus a hair, so float error cannot land us before it).
        return frames[KAN_LIP_CYCLE[n % len(KAN_LIP_CYCLE)]], (n + 1) * KAN_LIP_HOLD - st + 0.001

    def KanLips(closed, half, opened):
        # The displayable a generated layeredimage uses for the "speaking" mouth.
        return DynamicDisplayable(kan_lipflap, [renpy.displayable(p) for p in (closed, half, opened)])
