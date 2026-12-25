# As in the original, Yui's outing only gets the card of her own event and the other outings get the
# rest. The cards without a label here stay disabled until their routes are ported.
define KAN_FESTIVAL_CARDS = {
    KanChoice.CHOCOLATE_CLASS: ("Chocolate making class", "ch02_common_01_chocolate"),
    KanChoice.A_CAPPELLA: ("Acapella", "ch02_common_01_a_cappella"),
    KanChoice.VALENTINES_HISTORY: ("Presentation on Valentine's history and how it's viewed in the West", "ch02_common_01_valentines_history"),
    KanChoice.PLAY: ("A play", "ch02_common_01_play"),
    KanChoice.CHAMBER_PR: ("PR event for the CC and partner companies", "ch02_common_01_chamber_pr"),
}

label ch02_common_01:
    call ch02_common_01_clubroom from _call_ch02_common_01_clubroom
    call expression KAN_FESTIVAL_CARDS[kan_story_choices[KanPrompt.FESTIVAL]][1] from ch02_common_01_after_choice
    return
