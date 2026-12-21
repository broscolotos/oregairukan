# How the story script is laid out

```
game/story/flow.rpy                      label start: the order of the chapters
game/story/<chapter>/flow.rpy            calls the scenes in that chapter
game/story/<chapter>/<scene>/flow.rpy    scene label and, if split, the order of its parts
game/story/<chapter>/<scene>/*.rpy       numbered parts of a split scene
game/characters.rpy                      who can speak
```

```renpy
# game/story/flow.rpy
label start:
    call ch00_common_01
    return

# game/story/ch00/common_01/flow.rpy
label ch00_common_01:
    call ch00_common_01_bedroom
    call ch00_common_01_clubroom
    return

# game/story/ch00/common_01/01_bedroom.rpy
label ch00_common_01_bedroom:
    scene bg hachiman_room night
    hachiman "「…………」"
    komachi "「お兄ちゃん、入るよー？」"
    ...
    return
```

## Scenes

A scene is one script of the original game. Its label matches its decoded script, for example
`ch01_common_03` (original `og3_01com03`). Put it in `ch01/common_03/flow.rpy`. A split
scene calls numbered parts from that file. A single-file scene puts its dialogue there directly.

A scene ends with `return` and never says what comes after it. It is entered with `call`.

## Long scenes

A scene that changes place moves into a folder named after it, `game/story/<chapter>/<scene>/`,
one file per place. `flow.rpy` holds the scene's own label and `call`s the parts in order; each
part is a label `<scene>_<part>` that ends with `return`. The files are numbered so they sort in
play order. Split on a change of place, not on every beat; a part is allowed to be long.
`ch00/common_01/` is the example: `01_bedroom` and `02_clubroom`.

## Flow

`label start` in `game/story/flow.rpy` calls the chapter flows in order. Scene order and routing
within a chapter go in that chapter's `flow.rpy`.

## Characters

`game/characters.rpy` defines one character per tag in `docs/character-naming.md`, with its English
name, `image=<tag>` so the sprite's mouth moves while that character's voice plays, and
`kind=male` or `kind=female` for the blue or pink name plate.

A line spoken under the character's main Japanese name (比企谷八幡) uses the character
(`hachiman "「…」"`). Speakers with no tag (ふたり, ？？？, 保育士A（女）, ...) and name variants
(いろは, ☆★ゆい★☆) are written as a plain string, so that name shows: `"ふたり" "「…」"`.
Plain-string speakers use the default blue nameplate. Narration has no plate.

## Drafting a scene

```
python3 extras/scripts/kan_rpy.py ch00_common_01
```

Writes `game/story/ch00/ch00_common_01.rpy` from the decoded script: every line in Japanese, the
speaker, and each background change (`scene ... with dissolve` when the original cross-fades, a cut
otherwise). Then the file is edited by hand. The script never overwrites a scene file, and refuses a scene that already has a folder.

It refuses scenes with a choice or with a control code (`{0e}` and the like) still in the text.
Those are written by hand.

Not in the draft yet, because the mapping from the original is not known:

- music (`BGMplay` track ids are not matched to `game/audio/bgm` files, except the four listed in
  `docs/audio-naming.md`),
- sprites (`CHAload` ids are not matched to sprite names; `ch00_common_01` was matched by hand),
- voice lines.

## Choice cards

A "where do I go?" prompt (chapter 1) shows one face-down card per choice. The backs fade in, flip
over to the faces, and wait for a click. The picked card lights up and holds, the others flip
edge-on and vanish, then the picked card fades and the menu returns. Any number of choices fits;
past five or so the row shrinks.

```renpy
menu (screen="kan_cards"):
    "Now, where do I go..."
    "Hallway||廊下":
        jump ch01_hallway
    "Entrance||昇降口":
        jump ch01_entrance
    "Roof||屋上":
        jump ch01_roof
```

A caption is `Top label||vertical text`. Without `||` the caption is wrapped across the card. For a
list built at run time, call `renpy.display_menu([(caption, value), ...], screen="kan_cards")`.
The screen and timings are in `game/kan_cards.rpy`; the textures are drawn by
`python3 extras/scripts/kan_cards.py` into `game/gui/cards/`. Plain `menu:` still uses the bar
choices from `screen choice`.

## Camera and sprite slots

`game/kan_camera.rpy` holds what a scene needs to look like the original footage.

- `scene bg clubroom day at kan_cam(2.0, 350, 180)` zooms the picture 2x and puts the point
  (350, 180) of the 1920x1080 picture at the top left of the screen. It works on backgrounds and
  event pictures.
- `at kan_left3` and `at kan_right3` stand a sprite at 0.2221 and 0.7783 of the screen width when
  three characters share it; the middle one needs no `at`. `kan_left2` and `kan_right2` (0.2877 and
  0.7127) are for two characters.
- Every character sprite stands 93 px below the bottom of the screen, as in the original, so the
  feet are cut off. Sprites with an `at` slot get the same offset.
- `config.sticky_positions` is on: a sprite you show again, or that speaks, stays where it stands.

## Trying the scene-sprite lip cues

`ch00_common_01` has a trial lip track for its 130 voiced lines in
`game/lip_cues/ch00_common_01.json`. Start New Game and advance to Komachi's second
line, after `show komachi home mid_left`. Her full sprite uses the voice recording's
50 ms mouth cues. Face-size heads do not have animated mouth frames. The cues mark
silence as closed, speech as mostly half-open, and strong starts as briefly open;
they do not identify phonemes.

To compare against the old fixed loop, open the Ren'Py developer console with
Shift+O and enter `kan_use_voice_cues = False`; set it back to `True` to use the
new cues. Replay a voiced line after toggling. Outside this scene, the old loop
remains in use. If the console is unavailable, change `default kan_use_voice_cues`
in `game/kan_sprites.rpy` and reload the scripts with Shift+R.

To regenerate the cue data after changing scene voice lines, run:

```
python3 extras/scripts/kan_lip_cues.py game/story/ch00/common_01 > game/lip_cues/ch00_common_01.json
```

The generator reads the voice OGGs through ffmpeg but never changes them. Adjust
the `quiet` and `loud` thresholds in `extras/scripts/kan_lip_cues.py` if the mouth
opens too often or not enough, then regenerate and reload.
