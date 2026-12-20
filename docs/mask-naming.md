# Transition masks

```
game/images/mask/<name>.webp
```

27 grayscale control images, 768x384. Each is a map for a masked transition: the brightness of a pixel decides when that pixel changes from the old picture to the new one. Only `eye` is used so far (`eye_open` and `eye_close` in `game/animations.rpy`).

The name describes the picture. Which way a transition runs (from the dark side or from the light side) depends on how it is played, so the names say where the light is, not which way it moves.

| Name | Picture | Original |
|---|---|---|
| `ellipse_swirl` | concentric dark rings in an oval, edges slightly twisted | `mask00` |
| `clouds` | dark cloud noise | `mask01` |
| `gradient_horizontal` | light on the left, dark on the right | `mask02` |
| `gradient_vertical` | light on top, dark at the bottom | `mask03` |
| `waves` | vertical waves, scalloped at the bottom | `mask04` |
| `burst_dark_center` | dark star in the middle, soft rays | `mask05` |
| `burst_dark_thin_rays` | dark middle, thin dark rays, grey field | `mask06` |
| `burst_dark_x` | dark X through the middle, light corners | `mask07` |
| `burst_light_star` | light six-point star on black | `mask08` |
| `burst_light_center` | light burst in the middle, streaks to the edge | `mask09` |
| `spiral` | grey spiral | `mask10` |
| `stripes_horizontal` | horizontal stripes, fading to black on the right | `mask11` |
| `oval` | light oval on black, soft edge | `mask12` |
| `checker` | small checkerboard | `mask13` |
| `checker_diagonal` | diagonal checkerboard | `mask14` |
| `eye` | light lens-shaped slit, pointed at both ends: the eyelid in the bedroom scene | `mask15` |
| `band_vertical` | light vertical band, off centre | `mask16` |
| `band_horizontal` | light horizontal band across the middle | `mask17` |
| `streaks_horizontal` | horizontal brushed streaks, light left to dark right | `mask18` |
| `radial_streaks` | oval of fine rays on black | `mask19` |
| `band_horizontal_high` | light horizontal band above the middle | `mask20` |
| `clock_sweep` | angular gradient around the centre, seam at 12 o'clock | `mask21` |
| `clock_sweep_mirror` | the same, mirrored left to right | `mask22` |
| `streaks_vertical` | vertical brushed streaks, light on top | `mask23` |
| `chevron_right` | diagonal gradient that points right | `mask24` |
| `chevron_left` | diagonal gradient that points left | `mask25` |
| `bars_vertical` | thin vertical bars of gradient | `mask26` |

The ripped originals keep the grey in the alpha channel (six of them have plain white colour and nothing else). Ren'Py's `ImageDissolve` reads the colour channels and, with `reverse=True`, needs an opaque image, so every file here is rewritten as opaque grey (colour = the original alpha, alpha = 255), lossless. Use them directly: `ImageDissolve("images/mask/eye.webp", 1.2, 64)`. White pixels dissolve in first; `reverse=True` makes black pixels dissolve in first.

`eye` was found by comparing the shape of each mask at a few cut-off levels with a frame of the original game closing its eye on the bedroom desk. The script's own choice of mask is not decoded, so this is a match by shape.

The original files stay in `.omp/fixtures/mask` as `maskNN.png`.
