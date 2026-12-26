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

Time fades for each scene. Fade out the textbox and background at the end of the outgoing scene,
then reveal the new background and textbox at the start of the incoming scene. Keep quick
dissolves for continuous action, camera changes, and cutaways within a conversation.

## Long scenes

A scene that changes place moves into a folder named after it, `game/story/<chapter>/<scene>/`,
one file per place. `flow.rpy` holds the scene's own label and `call`s the parts in order; each
part is a label `<scene>_<part>` that ends with `return`. The files are numbered so they sort in
play order. Split on a change of place, not on every beat; a part is allowed to be long.
`ch00/common_01/` is the example: `01_bedroom` and `02_clubroom`.

## Flow

`label start` in `game/story/flow.rpy` calls the chapter flows in order. Scene order and routing
within a chapter go in that chapter's `flow.rpy`.

## Route choices and endings

The [Kan route guide](https://docs.google.com/document/d/1Te0fjcjrqvCDPOGIUhgGJtGjmDRyzyt84c745mfw91k/edit) defines the port's route rules. `game/kan_routes.rpy` applies them without affection points.

- `KanPrompt`, `KanChoice` and `KanRoute` name the IDs in code. Keep their string values stable: saves store those values, not enum members or displayed captions. When writing a prompt and choice directly, use `kan_story_choices[KanPrompt.FESTIVAL.value] = KanChoice.CONCERT.value`.
- `"Pick all three"` scenes add each completed stop's string ID to `kan_story_visits` after its scene returns. Build the next prompt from `kan_unvisited_route_stops`. Order does not count, and a stop cannot count twice.
- After the chosen festival event plays, `kan_story_route` matches its ID with the outing. Side outings require two distinct main-route clears. The guide's earlier location choices also gate Shizuka's and Saki's outings.
- `kan_bad_end_path` identifies the Zoo, Red Panda, A cappella detour before the Classroom choice. `kan_story_ending` checks the final choice and required stops. Café leads to Yui's ending. Window Shopping and Souvenir Corner are separate unlock scenes and do not clear Yui.
- Iroha's last choice (Tennis Court, Classroom, Hallway) does not change her ending: the original sets no flag on it. Only Classroom has a scene so far.
- Hiratsuka's activity menu (Karaoke, Bowling, Darts) is stored under `KanPrompt.ACTIVITY` and played by the next scene. Only Bowling has a scene so far. Her walk visits all three places.
- The festival prompt shows only the chocolate class on Yui's outing, and the other four events on every other outing.
- `game/story/flow.rpy` records a clear in `persistent.kan_cleared_endings` only after its ending label returns. Ending labels are `ending_<route>` and `ending_bad_00`. Choices and visits belong to the current save and roll back with it.

A card stays disabled until its target label exists. To add an outing, implement its dispatcher in `game/story/ch01/flow.rpy`. Put the festival and finale dispatch in `ch02` when those scenes are available.

## Characters

`game/characters.rpy` defines one character per tag in `docs/character-naming.md`, with the name on
the plate in the English playthrough videos, `image=<tag>` so the sprite's mouth moves while that character's voice plays, and
`kind=male` or `kind=female` for the blue or pink name plate.

A line spoken under the character's main Japanese name (比企谷八幡) uses the character
(`hachiman "「…」"`). Speakers with no tag (ふたり, ？？？, 保育士A（女）, ...) and name variants
(いろは, ☆★ゆい★☆) are written as a plain string, so that name shows: `"ふたり" "「…」"`.
Plain-string speakers use the default blue nameplate. Narration has no plate.

While a speaker is still `"???"`, show the head as a black shape:
`show head tobe school_uniform face_center happy at kan_head_silhouette`. `hide head` it before the next head.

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
    "Hallway":
        jump ch01_hallway
    "Entrance":
        jump ch01_entrance
    "Roof":
        jump ch01_roof
```

English captions wrap near the top of each card. For a list built at run time, call
`renpy.display_menu([(caption, value), ...], screen="kan_cards")`.
The screen and timings are in `game/kan_cards.rpy`. It crops the original blue back, idle
face, and highlighted face from `game/images/system/data01.webp`. Unavailable cards use
the same idle artwork but cannot be selected. Plain `menu:` uses `screen choice`.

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

## Scene-sprite lip cues

Every scene with voiced lines has a lip track in `game/lip_cues/<scene>.json`. A full
sprite uses the voice recording's 25 ms mouth cues. Face-size heads do not have animated
mouth frames. The cues mark silence as closed. During speech the mouth opens when loudness
rises and closes a step when it dips, holding each shape for at least 100 ms; they do not
identify phonemes.

`game/kan_sprites.rpy` loads every json in `game/lip_cues/`. A scene without one falls
back to the fixed four-frame loop.

To regenerate cue data after adding or changing scene voice lines, run:

```
python3 extras/scripts/kan_lip_cues.py game/story/ch00/common_01 > game/lip_cues/ch00_common_01.json
```

For a split scene pass its folder, as shown. The generator reads the voice OGGs through
ffmpeg but never changes them. If the mouth moves too often or not enough, adjust `DIP`,
`RISE`, `MIN_HOLD` or the `quiet` and `loud` thresholds in
`extras/scripts/kan_lip_cues.py`, then regenerate and reload.

To compare against the fixed loop, open the Ren'Py developer console with Shift+O and
enter `kan_use_voice_cues = False`; set it back to `True` to use the cues. Replay a
voiced line after toggling. If the console is unavailable, change
`default kan_use_voice_cues` in `game/kan_sprites.rpy` and reload the scripts with
Shift+R.
