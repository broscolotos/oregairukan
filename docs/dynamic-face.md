# Faces that change during a line

The original game sometimes switches a character's face while a line is still being spoken.
`kan_face_at` in `game/kan_faces.rpy` does the same.

## Usage

Show the first face as usual, then give the time and the next face before the line:

```renpy
show head komachi home face_center happy
show komachi mid_center happy with dissolve
$ kan_face_at(3.5, "komachi annoyed")
voice "audio/voice/00/CMM/01/KO/ko001.ogg"
komachi "I was wondering how your packing was going..."
```

`kan_face_at(seconds, name)`:

- `seconds` counts from the start of the line and its voice.
- `name` is the character tag and the new expression, as in a `show` statement. It may also name
  a view (`"komachi mid_left happy"`); the head by the textbox then turns the same way.

Keep `voice` directly above the character line, so `$ kan_face_at(...)` goes above `voice`.

If the line starts with the face already on screen, it needs no `show` of its own:

```renpy
$ kan_face_at(10.1, "komachi happy")
voice "audio/voice/00/CMM/01/KO/ko006.ogg"
komachi "Besides, you seem like you'd think cooking is a drag..."
```

For more than one change in a line, call `kan_face_at` once for each, earliest first. The last
call is the face the line ends on.

## What happens

- At the given time the sprite cross-fades over 16 frames at 60 fps (about 0.27 s). The head by
  the textbox switches when the fade ends.
- The new face stays after the line.
- A line that ends before the time (click, auto-forward, fast skip) goes to the last face at once.
- The timer stops while the game menu is open. Rollback and loading play the line again from its
  first face.
- A character who is not on screen is not added. A head switches only if it already shows that
  character.

The cues are timers in `screen say` (`game/screens.rpy`), so they only run on lines shown by that
screen.

## Finding the original times

```
python3 extras/scripts/kan_scx.py faces ch00_common_01
```

It reads the original script from `.omp/fixtures/` and prints one row for each timed change:

|Column|Meaning|
|---|---|
|`box`|Message box number of the line in the original script|
|seconds|Time from the start of the voice|
|voice|Original voice name; `og00com01_kom001` is `ko001.ogg` above|
|faces|Character, outfit, view and expression, before `->` after|
|text|Start of the Japanese line|

Use the expression after `->` in `kan_face_at`, and start the line on the one before it.

A row that says `not a face change, see walk` is a timed pan or effect. Read it with
`kan_scx.py walk <scene>`; `kan_face_at` does not cover it. A scene with no timed changes prints
nothing.
