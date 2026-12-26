# Camera and slot transforms for story scenes. Measured against the original game's footage.

# Zooms a 1920x1080 picture by `z` and puts the point (x, y) of the unzoomed picture at the
# top left of the screen. The visible part is x..x + 1920 / z by y..y + 1080 / z.
#     scene bg clubroom day at kan_cam(2.0, 350, 180)
transform kan_cam(z, x, y):
    zoom z
    xpos (-int(x * z))
    ypos (-int(y * z))

# The camera moving from one kan_cam view (z0, x0, y0) to another (z1, x1, y1) in t seconds.
transform kan_cam_pan(z0, x0, y0, z1, x1, y1, t):
    anchor (0.0, 0.0)
    zoom z0
    xpos (-int(x0 * z0))
    ypos (-int(y0 * z0))
    ease t zoom z1 xpos (-int(x1 * z1)) ypos (-int(y1 * z1))

# The camera at the kan_cam view (z, x, y0), dipping to height y1 and back twice, t seconds each way.
transform kan_cam_bob(z, x, y0, y1, t):
    zoom z
    xpos (-int(x * z))
    ypos (-int(y0 * z))
    block:
        ease t ypos (-int(y1 * z))
        ease t ypos (-int(y0 * z))
        repeat 2

# Where a sprite stands when two or three characters share the screen. The centre of the sprite
# goes at 0.2221 / 0.5 / 0.7783 of the screen width for three, 0.2877 / 0.7127 for two.
#     show iroha school_uniform mid_center worried at kan_left3
transform kan_left3:
    xpos 0.2221
    xanchor 0.5
    ypos 1.0
    yanchor 1.0
    yoffset 93

transform kan_right3:
    xpos 0.7783
    xanchor 0.5
    ypos 1.0
    yanchor 1.0
    yoffset 93

transform kan_left2:
    xpos 0.2877
    xanchor 0.5
    ypos 1.0
    yanchor 1.0
    yoffset 93

transform kan_right2:
    xpos 0.7127
    xanchor 0.5
    ypos 1.0
    yanchor 1.0
    yoffset 93

# The original game draws every character sprite 93 px (of 1080) lower than the bottom of the
# screen, so the feet are cut off. Every character tag gets this as its default placement.
transform kan_stand:
    xpos 0.5
    xanchor 0.5
    ypos 1.0
    yanchor 1.0
    yoffset 93

transform kan_ch01_stand(x):
    xpos x
    ypos 1170
    xanchor 0.5
    yanchor 1.0
    xoffset 0
    yoffset 0

# A character that speaks is shown again by the say statement, without an `at` clause. Without this
# line that resets her to the default placement, so a sprite at a slot jumps to the centre.
define config.sticky_positions = True

init 2 python:
    for _tag in renpy.get_available_image_tags():
        if _tag != "head" and "face_center" in (renpy.get_ordered_image_attributes(_tag) or ()):
            config.tag_transform[_tag] = kan_stand
