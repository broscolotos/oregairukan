# The original only shows the card of the current outing's event.
define KAN_FESTIVAL_CARDS = {
    KanChoice.CHOCOLATE_CLASS: ("Chocolate making class", "ch02_common_01_chocolate"),
}

label ch02_common_01:
    call ch02_common_01_clubroom
    call expression KAN_FESTIVAL_CARDS[kan_story_choices[KanPrompt.FESTIVAL]][1] from ch02_common_01_after_choice
    return
