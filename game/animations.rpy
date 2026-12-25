define moveinleft_dissolve = ComposeTransition(dissolve, after=moveinleft)
define moveinright_dissolve = ComposeTransition(dissolve, after=moveinright)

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
