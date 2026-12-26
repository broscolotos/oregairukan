# The card that marks a change of narrator: the empty backdrop, then the narrator on it.
# blank_a is the blue backdrop (Hachiman), blank_b the pink one (the girls).
# The argument must not be called "narrator": that would shadow Ren'Py's narrator character.
label kan_eyecatch(backdrop, card):
    scene expression ("ending " + backdrop)
    with Dissolve(1.0)
    pause 1.0
    scene expression ("ending " + card)
    with dissolve
    pause 1.8
    return
