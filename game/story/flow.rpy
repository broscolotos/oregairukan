# The order of the story. `start` is the only place that knows which scene comes after which.
#
# Every scene is a label named after its decoded script (ch00_common_01 is og3_00com01), lives in
# game/story/<chapter>/<scene>.rpy and ends with `return`, so a scene never says what follows it.
# To reorder, add or branch, edit this file only. See docs/story-structure.md.

label start:
    call ch00_common_01
    return
