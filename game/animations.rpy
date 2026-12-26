# A character sprite sliding into its slot. Show it `with Pause(duration)` to wait.
#     show yui school_uniform mid_center happy at kan_ch01_stand(960), KanEnterRight(0.5, dissolve=False)
# distance is in half screens: 1 starts half a screen right of the slot, 0.5 a quarter, negative from the left.
# duration is in seconds, dissolve fades the sprite in while it slides.
# A later `show` of the sprite (a new face, or the say statement's speaking attribute) runs this
# transform again. `animation` times it from when the sprite appeared, so that continues the slide
# instead of replaying it, and a sprite already on screen does not slide at all.
# Ren'Py's movein transitions cannot be used here: they crash on the say screen's Layer("head").
transform KanEnterRight(distance=1.0, duration=0.5, dissolve=True):
    animation
    xoffset distance * config.screen_width / 2
    alpha (0.0 if dissolve else 1.0)
    linear duration xoffset 0 alpha 1.0

# The mask is 768x384; scale it to the game's screen size (gui.init in gui.rpy) so the eye fills the screen.
define eye_mask = Transform("images/mask/eye.webp", xysize=(config.screen_width, config.screen_height))
define eye_close = ImageDissolve(eye_mask, 1.2, 64, reverse=True)
define eye_open = ImageDissolve(eye_mask, 1.2, 64)

# A soft-edged wipe that travels from the right edge to the left one.
define wipe_left_soft = ImageDissolve(im.Scale("images/mask/gradient_horizontal.webp", config.screen_width, config.screen_height), 0.4, 32, reverse=True)

# The white vignette over a remembered scene.
image flashback = "images/effect/flashback.webp"

# Soft-edged wipes and masks of the original's transitions.
define wipe_right_soft = ImageDissolve(im.Scale("images/mask/gradient_horizontal.webp", config.screen_width, config.screen_height), 0.5, 32)
define steam_clear = ImageDissolve(im.Scale("images/mask/clouds.webp", config.screen_width, config.screen_height), 2.0, 64, reverse=True)
define burst_open = ImageDissolve(im.Scale("images/mask/burst_dark_center.webp", config.screen_width, config.screen_height), 0.2, 16, reverse=True)

image white = Solid("#fff")
define wipe_right_fast = ImageDissolve(im.Scale("images/mask/gradient_horizontal.webp", config.screen_width, config.screen_height), 0.2, 32)
