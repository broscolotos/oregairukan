# Music and sound effect names

```renpy
play music "audio/bgm/bgm52_stories_begin_in_the_calm_loop.ogg"
play sound "audio/sfx/doors/se04_13_door_knock.ogg"
```

Every file keeps its original name at the front, followed by a description:

| File | Meaning |
|---|---|
| `bgm/bgmNN_<title>_loop.ogg` | Track NN, the looping version. Use this one with `play music`. |
| `bgm/bgmNN_<title>_end.ogg` | The same track with an ending (up to 6 s longer). This is the version the music room plays. |
| `sfx/<folder>/<original>_<sound>.ogg` | A sound effect. The folder is its kind: `doors`, `tech`, `steps`, `animals`, ... |

`<title>` is an English rendering of the track's title in the game's own music room (for example
`bgm08` is 彼らの頭上に朝はやってくる。, `morning_comes_over_them`). The music room lists each
title's play time, and all 45 match their track's length to the second. Track 70 exists only with
an ending. `_nobgm.ogg` is the original's silent placeholder.

A sound effect is named after what the original script is doing wherever the game plays it, plus
the shape of the sound (a knock is two sharp hits). Sounds that no story scene plays keep their
original name (`seNN_MM.ogg`): there is no context to name them from. Names marked `(guess)` in
the table were picked from thin evidence; fix them when you hear them.

## Changing a name

The names are in `extras/scripts/names/audio/bgm.toml` and `sfx.toml`. Edit a line and run:

```
python3 extras/scripts/kan_audio.py apply
```

It renames the file and rewrites every `"audio/..."` path in `game/**/*.rpy` to the new name.
`kan_audio.py name se04_13` prints the current name of an original file. Never rename the files by
hand: `names/audio/audio_files.json` records where each original file is now.

## How the original game picks a sound

`SEplay` in the original bytecode gives a sound by number: its index in the sorted list of the
original `seNN_MM` names (264 files). `kan_audio.py name` takes that original name, so
`SEplay ... 165` is the 166th name, `se04_13`. `BGMplay` track ids are mostly not matched to files
yet. Four were matched by comparing the original footage of `ch00_common_01` with the files:
track 70 is `bgm61`, 72 is `bgm62`, 76 is `bgm64` and 38 is `bgm41`.
