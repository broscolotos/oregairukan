# mvl_split.py

Turns the ripped Kan character sprites into Ren'Py `layeredimage` parts with semantic names: a body
per rig, a face layer and three mouth frames per expression (lossless WebP), and one generated
`<tag>.rpy` per character. The input is `.omp/fixtures/chara`, one flat folder of rig pairs: an
atlas `<code>_<rig>.webp` and a layout `<code>_<rig>_.mvl` (for example `yuk_lal.webp` and
`yuk_lal_.mvl`). Design and decisions: `.omp/docs/character-sprites.md`.

Every run proves, from the files it wrote, that body + face + mouth equals the expression piece
rendered from the atlas, pixel for pixel, for every expression and every mouth frame.

Needs Python 3.11+, Pillow with WebP, and NumPy (`pip install pillow numpy`).

## Run

```
python3 extras/scripts/mvl_split.py <input_dir> <output_dir> [--names DIR] [--only TAG ...]
                                    [--image-prefix PREFIX] [--check-dir DIR] [--jobs N]
```

```
# one character, into a scratch folder
python3 extras/scripts/mvl_split.py .omp/fixtures/chara .omp/scratch/out --only yukino

# everything, straight into the game, with reference composites kept outside the game
python3 extras/scripts/mvl_split.py .omp/fixtures/chara game/images/chara --check-dir .omp/scratch/check
```

| Option | Meaning |
|---|---|
| `--names DIR` | Name tables, one `<tag>.toml` per character. Default `extras/scripts/names/`. |
| `--only TAG ...` | Only these characters (tags, not rip codes). |
| `--image-prefix` | Path of `<output_dir>` as seen from `game/`. Default: derived when `<output_dir>` is inside a `game/` folder, otherwise `images/chara`. |
| `--check-dir DIR` | Also write the idle full composite of every expression (PNG) for contact sheets. Never inside the shipped tree. |
| `--jobs N` | Rigs processed in parallel (default 6). A big rig holds a few hundred MB. |

Inputs are only read. Output for a character is replaced on every run (`<tag>/<size>/` folders and
`<tag>.rpy`). The script prints one summary line per character and exits 1 if any character
failed or is not pixel-exact:

```
yukino  rigs 60  sizes face,far,mid,near  outfits 5  expressions 14  bodies 69  layers 1765  files 2275  webp 43.6 MB  alpha straight  exact 1700/1700  frame-lines 15  wide 0
```

Lines below it list what needs a look:

- `frame` (counted as `frame-lines`): a piece that carried a frame line outside the figure; the
  line was removed (see below).
- `wide` (counted as `wide`): content outside the figure box that is not a frame line. The canvas
  grows to hold it. None in the current rip.
- `flag`: an expression whose mouth frames are not closed < half < open by dark pixel count in
  the mouth region (to be checked by eye).

## Name tables

`names/<tag>.toml` is the only place the rip letters appear. A missing or incomplete table is an
error; there is no `e01` fallback.

```toml
tag = "yukino"                 # game tag, same as the file name
codes = ["yuk"]                # rip codes (file prefixes); haruno is ["hal"]

[outfit]                       # second letter of the rip name -> outfit name
a = "school_uniform"

[expression]                   # expression index -> name
"01" = "pout"

[expression_override.lal]      # optional: an index that means something else in one rig
"05" = "sly"                   # rig = <size letter><outfit letter><facing letter>, lowercase
```

Rules, all checked (exit 1, message names the character, rig and index): every outfit letter and
every expression index in the rip is mapped; names are `[a-z][a-z0-9_]*`; outfit names are unique;
an expression name is unique within a rig; no name is used both as outfit and expression; no name
is a layeredimage keyword, `speaking`, a group name, or a view word such as `mid_center`; two rigs
never resolve to the same size/outfit/facing.

Size letters: `f` face, `s` far, `m` mid, `l` near. Facing letters: `c` center, `l` left, `r` right.
Every rip code in the input folder needs a table.

## Output

```
<output_dir>/<tag>/<tag>.rpy                                   the layeredimage, paths relative to game/
<output_dir>/<tag>/<size>/<outfit>/<facing>/
    <tag>_<size>_<outfit>_<facing>_body.webp                   _body_p1, _body_p2 when a rig has several bodies
    <expression>/<tag>_<size>_<outfit>_<facing>_<expression>_face.webp    skipped when empty
    <expression>/..._mouth1.webp  _mouth2.webp  _mouth3.webp   closed, half, open
```

Example: `yukino/mid/school_uniform/left/pout/yukino_mid_school_uniform_left_pout_mouth2.webp`.

Which body an expression uses is decided by the generator (identical pixels are shared). It is never
part of the `show` line. Rigs without mouth pieces (the face crops) get no mouth layers.

## Canvas and origin

The origin of the layout (MVL point (0, 0)) is the horizontal reference and every figure ends at
MVL y 720. The canvas of a rig is made symmetric around that origin: its width is twice the
largest distance from the origin to the figure, its bottom is the bottom of the figure. Face,
mouth and body layers of a rig share one canvas, so they line up without offsets.

## Frame lines

Some pieces carry a thin frame line far outside the figure (2 px lines that stretch a piece to
x -1000..1000). A piece that reaches more than 60 px past the median box of its rig is checked: rows and
columns that span 90% of the width or 80% of the height of the piece and lie outside the figure box
are removed. The count of removed pixels is printed as a `frame` line, and the number of pieces
as `frame-lines` in the summary. Pixels inside the figure box are never touched.

## Use in the game

`game/kan_sprites.rpy` is the helper (speaking attribute, lip flap). It must be in the game once.
Put a character's folder in `game/images/chara/<tag>/`, then:

```renpy
define yuk = Character("Yukino", image="yukino")

show yukino school_uniform mid_left pout at center
yuk "Hello."
show yukino happy              # only the expression changes
show yukino near_center        # only size and facing change
```

- One image per character: `show <tag> <outfit> <size>_<facing> <expression>`. Outfit,
  size/facing and expression are attribute groups; later `show` lines keep the groups they do not
  name, like any layeredimage. Sizes are `face far mid near`, facings `center left right`.
  `show yukino` alone uses the defaults printed in the `.rpy` header.
- `at center` etc. positions the sprite. Every layeredimage is anchored at the bottom centre of its
  canvas (`xanchor 0.5`, `yanchor 1.0`). Because the canvas is symmetric around the MVL origin, the
  origin sits at the position and the figure bottom at the bottom of the screen for every size and
  facing, so no per-line offsets are needed. Figures are drawn off-centre around the origin.
- The `Character(image=...)` tag must be the same tag. While that character speaks, Ren'Py adds
  the `speaking` attribute and the mouth flaps closed, half, open, half, each frame held for
  `KAN_LIP_HOLD` seconds (0.1, in `game/kan_sprites.rpy`), only while the `voice` channel plays.
  With a `game/lip_cues/<scene>.json` track (made by `kan_lip_cues.py`) the mouth follows the
  voice recording's 50 ms cues instead. The mouth is closed otherwise.
- Every combination is only available where the rip has it: the `.rpy` header lists the views per
  outfit. An unavailable combination shows nothing for the missing layers.
- Generated files are overwritten on every run. Fix the script or the name tables, not the output.

## Helpers

- `contact_sheet.py <input_dir> <code> <out.png> [--size l] [--facing c] [--height 360]` draws
  outfits (rows) against expression indices (columns) with the rip letters as labels, for filling
  `names/<tag>.toml`. `<input_dir>` is the rip folder, `<code>` a three letter code such as `yuk`.
- `kan_rpy.py <scene>` drafts `game/story/<chapter>/<scene>.rpy` from the decoded script (Japanese
  dialogue, speakers, background changes) and never overwrites an existing scene. See
  `docs/story-structure.md`.
