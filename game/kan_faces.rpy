# A face that changes while a line is being spoken, as in the original game:
#     show komachi mid_center happy with dissolve
#     $ kan_face_at(3.5, "komachi annoyed")
#     voice "audio/voice/00/CMM/01/KO/ko001.ogg"
#     komachi "I was wondering how your packing was going..."
# The time is in seconds from the start of the line and its voice. The sprite cross-fades, then
# the head next to the textbox switches. A line dismissed early goes to the last face at once.
# `python3 extras/scripts/kan_scx.py faces <scene>` lists the original times and faces.
default kan_face_cues = []

init python:
    KAN_FACE_FADE = 16 / 60.0

    # Not a `default`: statement callbacks already run while the defaults are being set.
    kan_face_ended = []

    def kan_face_at(seconds, name):
        store.kan_face_cues = kan_face_cues + [(seconds, name)]

    def kan_face_change(name):
        tag, _, attributes = name.partition(" ")
        if renpy.showing(tag) and not set(attributes.split()) <= set(renpy.get_attributes(tag)):
            renpy.show(name)
            renpy.transition(Dissolve(KAN_FACE_FADE), layer="master")

    def kan_face_change_head(name):
        tag, _, attributes = name.partition(" ")
        if tag in (renpy.get_attributes("head") or ()):
            renpy.show("head " + attributes)

    def kan_face_finish():
        if kan_face_cues:
            for _seconds, name in kan_face_cues:
                kan_face_change(name)
                kan_face_change_head(name)
            store.kan_face_ended = kan_face_cues
            store.kan_face_cues = []

    def kan_face_say(event, **kwargs):
        if event == "end":
            kan_face_finish()

    # After a line Ren'Py puts back the attributes its speaker had before it, which undoes the
    # change. The next statement starts by showing the last face again.
    def kan_face_keep(statement):
        if kan_face_ended:
            for _seconds, name in kan_face_ended:
                if renpy.showing(name.partition(" ")[0]):
                    renpy.show(name)
            store.kan_face_ended = []

    config.all_character_callbacks.append(kan_face_say)
    config.fast_skipping_callbacks.append(kan_face_finish)
    # First, so that no other callback draws a frame with the old face.
    config.statement_callbacks.insert(0, kan_face_keep)
