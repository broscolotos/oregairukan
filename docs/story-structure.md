# How the story script is laid out

```
game/story/flow.rpy                      label start: the order of the scenes
game/story/<chapter>/<scene>.rpy          one scene per file, one label per scene
game/characters.rpy                      who can speak
```

```renpy
# game/story/flow.rpy
label start:
    call ch00_common_01
    return

# game/story/ch00/ch00_common_01.rpy
label ch00_common_01:
    scene bg hachiman_room night
    hachiman "「…………」"
    komachi "「お兄ちゃん、入るよー？」"
    ...
    return
```

## Scenes

A scene is one script of the original game. Its label, its file name and the name of its decoded
script are the same, for example `ch00_common_01` (the original `og3_00com01`, see
`.omp/docs/script-format.md`). The chapter folder is the first four letters of the name.

A scene ends with `return` and never says what comes after it. It is entered with `call`.

## Flow

`label start` in `game/story/flow.rpy` calls the scenes in order. This is the job of `main00.scx` in
the original game, which also launches each scene and waits for it to return. Choices that pick a
route, flags, and the order of scenes all go here. To move, add or drop a scene, edit this file only.

## Characters

`game/characters.rpy` defines one character per tag in `docs/character-naming.md`, with its English
name, `image=<tag>` so the sprite's mouth moves while that character's voice plays, and
`kind=male` or `kind=female` for the blue or pink name plate.

A line spoken under the character's main Japanese name (比企谷八幡) uses the character
(`hachiman "「…」"`). Speakers with no tag (ふたり, ？？？, 保育士A（女）, ...) and name variants
(いろは, ☆★ゆい★☆) are written as a plain string, so that name shows: `"ふたり" "「…」"`.

## Drafting a scene

```
python3 extras/scripts/kan_rpy.py ch00_common_01
```

Writes `game/story/ch00/ch00_common_01.rpy` from the decoded script: every line in Japanese, the
speaker, and each background change (`scene ... with dissolve` when the original cross-fades, a cut
otherwise). Then the file is edited by hand. The script never overwrites a scene file.

It refuses scenes with a choice or with a control code (`{0e}` and the like) still in the text.
Those are written by hand.

Not in the draft yet, because the mapping from the original is not known:

- music (`BGMplay` track ids are not matched to `game/audio/bgm` files),
- sprites (`CHAload` ids are not matched to sprite names),
- voice lines.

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
python3 extras/scripts/kan_lip_cues.py game/story/ch00/ch00_common_01.rpy > game/lip_cues/ch00_common_01.json
```

The generator reads the voice OGGs through ffmpeg but never changes them. Adjust
the `quiet` and `loud` thresholds in `extras/scripts/kan_lip_cues.py` if the mouth
opens too often or not enough, then regenerate and reload.
