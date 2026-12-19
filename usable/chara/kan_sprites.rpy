define config.speaking_attribute = "speaking"

init -10 python:
    KAN_LIP_CYCLE = (0, 1, 2, 1)

    def kan_lipflap(st, at, frames, delay=0.08):
        if renpy.music.is_playing("voice"):
            return frames[KAN_LIP_CYCLE[int(st / delay) % 4]], delay
        return frames[0], 0.05

    def KanLips(*paths):
        return DynamicDisplayable(kan_lipflap, [renpy.displayable(p) for p in paths])
