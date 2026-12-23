define moveinleft_dissolve = ComposeTransition(dissolve, after=moveinleft)
define moveinright_dissolve = ComposeTransition(dissolve, after=moveinright)

# The mask is 768x384; scale it to the game's screen size (gui.init in gui.rpy) so the eye fills the screen.
define eye_mask = Transform("images/mask/eye.webp", xysize=(config.screen_width, config.screen_height))
define eye_close = ImageDissolve(eye_mask, 1.2, 64, reverse=True)
define eye_open = ImageDissolve(eye_mask, 1.2, 64)

# A soft-edged wipe that travels from the right edge to the left one.
define wipe_left_soft = ImageDissolve(im.Scale("images/mask/gradient_horizontal.webp", config.screen_width, config.screen_height), 0.4, 32, reverse=True)