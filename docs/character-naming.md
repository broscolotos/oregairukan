# Showing a character

```renpy
show <character> <outfit> <size>_<facing> <expression> at <position> with <transition>
```

```renpy
show yukino school_uniform mid_left pout at center with dissolve
```

This shows Yukino in her school uniform, at medium size, turned left, with the `pout` expression, standing at the centre of the screen, faded in with `dissolve`.

| Part | Meaning | Example |
|---|---|---|
| `<character>` | character tag; also the `image=` of the `Character(...)` | `yukino` |
| `<outfit>` | what she wears | `school_uniform` |
| `<size>_<facing>` | one attribute: size, underscore, facing | `mid_left` |
| `<expression>` | face | `pout` |
| `at <position>` | where she stands on screen (a Ren'Py transform, not part of the image) | `center`, `left`, `right` |

Facing says which way the character turns. `at left` / `at center` / `at right` says where on the screen she stands. They are independent: `show yukino mid_left at right` is valid.

## Defaults

Every part except the character can be left out. A part that is left out keeps its current value, or the default if the character is not on screen yet.

| Part | Default |
|---|---|
| outfit | the first outfit in the character's list below |
| size and facing | `mid_center` |
| expression | the first expression in the character's list below |

```renpy
show yukino                      # school_uniform, mid_center, pout
show yukino school_uniform pout  # facing left out: mid_center
show yukino happy                # on screen already: only the expression changes
show yukino near_center          # only size and facing change
show yukino coat                 # only the outfit changes
```

Attribute order does not matter. `show yukino pout mid_left school_uniform` is the same image.

## Talking

The mouth moves while a voice line plays, for the character whose `Character(...)` has the matching `image=`:

```renpy
define yukino = Character("Yukino", image="yukino")
```

## The head next to the textbox

The head at the bottom left of the textbox is shown and hidden by the script, like a sprite. It
stays until it is hidden or replaced, whoever speaks:

```renpy
show head komachi home vhappy               # Komachi's head, home outfit, vhappy
komachi "「お兄ちゃん、入るよー？」"
show head pout                              # only the expression changes
komachi "「何が？」"
show head yui                               # another character's head replaces it
hide head
```

`head <character>` takes the same outfit and expression names as the sprite. The size is always
`face`; a size and facing such as `mid_left` keeps only its facing (`face_left`). It is drawn
inside the say screen, so it goes away with the textbox. Hachiman and Taishi have no sprite set,
so they have no head. The code is in `game/kan_sprites.rpy`.

## All values

Sizes: `face` (head crop), `far`, `mid`, `near` (largest).
Facings: `center`, `left`, `right`. Not every character has every facing.
Size and facing are written together: `face_center`, `far_left`, `mid_right`, `near_center`, ...

### ebina

- outfit: `school_uniform`, `home`, `coat` (default `school_uniform`)
- size: `face`, `far`, `mid`, `near`
- facing: `center`, `left`
- expression: `happy`, `vhappy`, `annoyed`, `surprised`, `pout`, `relieved`, `angry`, `worried`, `frown` (default `happy`)

### haruno

- outfit: `sweater`, `home`, `coat`, `heavy_coat` (default `sweater`)
- size: `face`, `far`, `mid`, `near`
- facing: `center`, `left`
- expression: `happy`, `vhappy`, `angry`, `sad`, `worried`, `surprised`, `annoyed`, `sly` (default `happy`)

### hayama

- outfit: `school_uniform`, `coat`, `winter_coat` (default `school_uniform`)
- size: `face`, `far`, `mid`, `near`
- facing: `center`, `right`
- expression: `happy`, `vhappy`, `frown`, `annoyed`, `worried`, `relieved`, `surprised`, `sad`, `pout` (default `happy`)

### hiratsuka

- outfit: `school_uniform`, `home`, `coat` (default `school_uniform`)
- size: `face`, `far`, `mid`, `near`
- facing: `center`, `left`
- expression: `happy`, `vhappy`, `frown`, `angry`, `sad`, `pout`, `surprised`, `unimpressed`, `annoyed`, `blush` (default `happy`)

### iroha

- outfit: `school_uniform`, `home`, `coat`, `dress` (default `school_uniform`)
- size: `face`, `far`, `mid`, `near`
- facing: `center`, `left`, `right`
- expression, facing `center`: `happy`, `vhappy`, `annoyed`, `pout`, `unimpressed`, `worried`, `surprised`, `sad`, `frown`, `blush`
- expression, facing `left`: `happy`, `vhappy`, `annoyed`, `pout`, `unimpressed`, `worried`, `surprised`, `sad`, `frown`, `blush`, `angry`
- expression, facing `right`: `happy`, `vhappy`, `annoyed`, `pout`, `unimpressed`, `worried`, `surprised`, `sad`, `frown`, `blush`
- default expression: `happy`

### kaori

- outfit: `school_uniform` (default `school_uniform`)
- size: `face`, `far`, `mid`, `near`
- facing: `center`
- expression: `happy`, `vhappy`, `angry`, `worried`, `sad`, `closed`, `annoyed` (default `happy`)

### keika

- outfit: `hoodie`, `hoodie_coat`, `dress` (default `hoodie`)
- size: `face`, `far`, `mid`, `near`
- facing: `center`
- expression: `happy`, `vhappy`, `pout`, `annoyed`, `frown`, `sad`, `surprised` (default `happy`)

### komachi

- outfit: `school_uniform`, `home`, `coat`, `sobu_uniform` (default `school_uniform`)
- size: `face`, `far`, `mid`, `near`
- facing: `center`, `left`
- expression: `happy`, `vhappy`, `frown`, `annoyed`, `pout`, `sad`, `surprised`, `unimpressed`, `angry`, `blush` (default `happy`)

### meguri

- outfit: `school_uniform`, `home`, `coat` (default `school_uniform`)
- size: `face`, `far`, `mid`, `near`
- facing: `center`
- expression: `happy`, `vhappy`, `frown`, `sad`, `unimpressed`, `surprised`, `worried`, `angry` (default `happy`)

### saika

- outfit: `athletic`, `home`, `coat`, `hoodie` (default `athletic`)
- size: `face`, `far`, `mid`, `near`
- facing: `center`, `right`
- expression: `happy`, `vhappy`, `sad`, `frown`, `angry`, `pout`, `surprised`, `unimpressed`, `annoyed`, `blush` (default `happy`)

### saki

- outfit: `school_uniform`, `home`, `coat`, `suit` (default `school_uniform`)
- size: `face`, `far`, `mid`, `near`
- facing: `center`, `left`
- expression: `pout`, `happy`, `frown`, `angry`, `sad`, `worried`, `surprised`, `annoyed`, `unimpressed`, `blush` (default `pout`)

### tamanawa

- outfit: `school_uniform` (default `school_uniform`)
- size: `face`, `far`, `mid`, `near`
- facing: `center`
- expression: `happy`, `vhappy`, `unimpressed`, `angry`, `annoyed`, `neutral` (default `happy`)

### tobe

- outfit: `school_uniform`, `coat` (default `school_uniform`)
- size: `face`, `far`, `mid`, `near`
- facing: `center`
- expression: `happy`, `vhappy`, `angry`, `worried`, `sad`, `surprised`, `sly`, `frown`, `blush` (default `happy`)

### yui

- outfit: `school_uniform`, `home`, `coat`, `party` (default `school_uniform`)
- size: `face`, `far`, `mid`, `near`
- facing: `center`, `left`, `right`
- expression: `happy`, `vhappy`, `frown`, `annoyed`, `sad`, `pout`, `surprised`, `unimpressed`, `angry`, `blush` (default `happy`)

### yukino

- outfit: `school_uniform`, `home`, `coat`, `wedding_dress`, `night` (default `school_uniform`)
- size: `face`, `far`, `mid`, `near`
- facing: `center`, `left`, `right`
- expression, facing `center`: `pout`, `vhappy`, `happy`, `angry`, `annoyed`, `frown`, `surprised`, `unimpressed`, `stare`, `blush`, `avoid`, `sly`, `concerned`, `sad`
- expression, facing `left`: `pout`, `vhappy`, `happy`, `angry`, `annoyed`, `frown`, `surprised`, `unimpressed`, `stare`, `blush`
- expression, facing `right`: `pout`, `vhappy`, `happy`, `angry`, `annoyed`, `frown`, `surprised`, `unimpressed`, `stare`, `blush`
- default expression: `pout`

### yumiko

- outfit: `school_uniform`, `home`, `coat` (default `school_uniform`)
- size: `face`, `far`, `mid`, `near`
- facing: `center`, `left`
- expression: `happy`, `vhappy`, `frown`, `angry`, `sad`, `pout`, `surprised`, `unimpressed`, `annoyed`, `blush` (default `happy`)

### zaimokuza

- outfit: `school_uniform` (default `school_uniform`)
- size: `face`, `far`, `mid`, `near`
- facing: `center`
- expression: `happy`, `vhappy`, `frown`, `annoyed`, `sad`, `pout`, `surprised`, `unimpressed`, `angry`, `blush` (default `happy`)

## Exceptions

A combination that does not exist shows nothing for the missing layers. These do not exist:

- `yukino`: `avoid`, `sly`, `concerned` and `sad` exist only with facing `center`.
- `iroha`: `angry` exists only with facing `left`.
- `saki`: the `suit` outfit exists only with facing `left`.

Face-size sprites (`face_*`) have no mouth animation: the `speaking` attribute changes nothing there.

## Where the files are

```
game/images/chara/<character>/<size>/<outfit>/<facing>/<expression>/...
```

Generated from `.omp/fixtures/chara` by `extras/scripts/mvl_split.py`, using the name tables in `extras/scripts/names/<character>.toml`. Never edit the generated files. To rename an outfit or expression, edit the table and rerun the script.
