# Support for the generated character sprites (game/images/chara/<tag>/<tag>.rpy, made by
# extras/scripts/mvl_split.py). Needs no other file.

# Ren'Py adds this attribute to a character's image tag while that character speaks and removes
# it when the line is dismissed. Every generated layeredimage declares it. Character(image=...)
# must use the same tag as the image.
define config.speaking_attribute = "speaking"
default kan_use_voice_cues = True

init -10 python:
    import bisect
    import json

    # Cue times are 25 ms bins measured from the voice files, one json per scene.
    # Every `lip_cues/*.json` file is loaded, so new scenes use cues as soon as their
    # json exists. Scenes without one keep the fixed lip cycle as a fallback.
    KAN_VOICE_CUES = {}
    for _lip_path in sorted(renpy.list_files()):
        if not (_lip_path.startswith("lip_cues/") and _lip_path.endswith(".json")):
            continue
        with renpy.file(_lip_path) as _lip_file:
            for name, cues in json.load(_lip_file).items():
                KAN_VOICE_CUES[name] = ([point[0] for point in cues], [point[1] for point in cues])
    del _lip_path
    KAN_LIP_HOLD = 0.1
    KAN_LIP_CYCLE = (0, 1, 2, 1)

    def kan_lipflap(st, at, frames):
        playing = renpy.music.get_playing("voice")
        if playing is None:
            return frames[0], 0.05

        cues = KAN_VOICE_CUES.get(playing)
        if cues is not None and kan_use_voice_cues:
            pos = renpy.music.get_pos("voice")
            if pos is None:  # Before playback starts, or when voice is muted.
                return frames[0], 0.05
            times, levels = cues
            index = bisect.bisect_right(times, int(max(0.0, pos) * 40)) - 1
            return frames[levels[max(0, index)]], 0.025

        # Voices without a cue track keep the fixed loop.
        n = int(st / KAN_LIP_HOLD)
        return frames[KAN_LIP_CYCLE[n % len(KAN_LIP_CYCLE)]], (n + 1) * KAN_LIP_HOLD - st + 0.001

    def KanLips(closed, half, opened):
        # Only the scene sprite's speaking mouth; face-sized heads have no mouth frames.
        return DynamicDisplayable(kan_lipflap, [renpy.displayable(p) for p in (closed, half, opened)])

    def KanFlatten(child):
        # Every generated layeredimage is drawn through this (`at KanFlatten`). The body has holes
        # where the face goes and the face fills them exactly; drawn and scaled as separate
        # textures, the hole edges let the background through as speckles whenever the window is
        # not 1920x1080. Flattening at the virtual resolution (not the window's) composites the
        # layers pixel for pixel first, so only one finished picture is scaled.
        return Flatten(child, drawable_resolution=False)

    # The speaker's head next to the textbox: an image you show and hide yourself,
    #     show head komachi home vhappy
    #     show head pout                 (only the expression changes)
    #     hide head
    # drawn from the character's own layeredimage at the face size. Attributes work as for the
    # sprite; only the size changes: any view (mid_left, near_center, ...) becomes face_<facing>.
    import re as _kan_re
    _KAN_VIEW = _kan_re.compile(r"(face|far|mid|near)_(center|left|right)$")

    def kan_facing(attributes):
        for a in attributes:
            m = _KAN_VIEW.match(a)
            if m:
                return m.group(2)
        return "center"

    def kan_without_view(attributes):
        return tuple(a for a in attributes if not _KAN_VIEW.match(a))

    class KanHeadImage(LayeredImageProxy):
        def _duplicate(self, args):
            face = ("face_" + kan_facing(args.args),)
            return super(KanHeadImage, self)._duplicate(args.copy(args=kan_without_view(args.args) + face))

        def _choose_attributes(self, tag, attributes, optional):
            face = ("face_" + kan_facing(tuple(attributes) + tuple(optional or ())),)
            return super(KanHeadImage, self)._choose_attributes(
                tag, kan_without_view(attributes) + face, optional and list(kan_without_view(optional)))

# The say screen draws this detached layer between the textbox art and dialogue.
# Drawing it only there keeps the portrait hidden when the textbox is hidden.
define config.detached_layers += [ "head" ]
define config.tag_layer["head"] = "head"

# Where a head stands when shown without `at`: bottom left of the screen.
transform kan_head_position:
    xalign 0.0
    yalign 1.0

define config.tag_transform["head"] = kan_head_position

# The head of a speaker whose name is still "???": a black shape.
#     show head tobe school_uniform face_center happy at kan_head_silhouette
transform kan_head_silhouette:
    xalign 0.0
    yalign 1.0
    matrixcolor BrightnessMatrix(-1.0)

# One head image per generated character: every layeredimage with a face size.
init 1 python:
    for _tag in renpy.get_available_image_tags():
        if "face_center" in (renpy.get_ordered_image_attributes(_tag) or ()):
            renpy.image(("head", _tag), KanHeadImage(_tag))
