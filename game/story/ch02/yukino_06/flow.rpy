# Each stop runs to the end of the scene; only the rest area leads to Yukino's ending.
define KAN_YUKINO_06_CARDS = {
    KanChoice.REST_AREA: ("休憩所", "ch02_yukino_06_rest_area"),
    KanChoice.FOOD_STALLS: ("出店", "ch02_yukino_06_stalls"),
    KanChoice.STAGE: ("ステージ", "ch02_yukino_06_stage"),
}

label ch02_yukino_06:
    call ch02_yukino_06_festival from _call_ch02_yukino_06_festival
    call expression KAN_YUKINO_06_CARDS[kan_story_choices[KanPrompt.FINALE]][1] from ch02_yukino_06_after_choice
    return
