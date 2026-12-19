# mvl_split.py

Splits MAGES sprite atlases into Ren'Py `layeredimage` parts: a body per pose, one face layer per
expression, three mouth frames per expression, plus a generated `<name>.rpy` per character.
Body + face + mouth is checked against the original full image pixel for pixel on every run.

Needs Python 3, Pillow and NumPy (`pip install pillow numpy`).

## Run

```
python extras/scripts/mvl_split.py <input_dir> <output_dir> [--only NAME ...] [--image-prefix PREFIX]
```

Inputs, found recursively under `<input_dir>`:

- `x.png` + `x_.mvl` pairs (atlas + layout). Character name is `x`.
- A folder of already composed full PNGs without `.mvl` (`EBI_LAC01L0.png`, `EBI_FAC01.png`).

Examples:

```
# one character
python extras/scripts/mvl_split.py .omp/fixtures/chars/zoku out/zoku --only hay_sac

# everything
python extras/scripts/mvl_split.py .omp/fixtures/chars/zoku out/zoku
python extras/scripts/mvl_split.py .omp/fixtures/chars/org  out/org
python extras/scripts/mvl_split.py usable/chara             out/kan
```

Inputs are only read. Prints one summary line per character (`exact K/K` must be full) and exits 1
if any character failed.

## Output

```
<output_dir>/
  kan_sprites.rpy                       copy into game/ once (lip flap helper)
  <name>/                               copy into game/images/chara/<name>/
    <name>_body.png | _body_p1.png ...  one body per pose
    <name>_face_<state>.png             face layer (skipped when empty)
    <name>_mouth_<state>_<1..3>.png     closed, half, open
    <name>.rpy                          the layeredimage
  _check/<name>/<name>_full_<state>.png full reference composites, do not ship
```

If a character's input sits in a subfolder, the same subfolder is kept under `<output_dir>`.

All layers share one canvas per character, so they stack without offsets.

`--image-prefix` sets the path written into the `.rpy`. Default: the path relative to `game/` if
`<output_dir>` is inside a `game` folder, else `images/chara/<name>`.

## Use in the game

Copy `kan_sprites.rpy` and a character folder into `game/`, then:

```renpy
define hay = Character("Hay", image="hay")

show hay sac e03
hay "Hello."
```

- Image name: `<first part> <rest>` of the file name (`hay_sac` -> `hay sac`). Characters sharing the
  first part share one image tag, so `show` replaces the previous sprite.
- Expressions are numbered (`e01`, `e02`, ...), taken from the MVL piece names.
- The mouth flaps only while that character speaks and a voice clip is playing. The
  `Character(image=...)` tag must match the image tag.
- Generated files are overwritten on every run; edit the script, not the output.
