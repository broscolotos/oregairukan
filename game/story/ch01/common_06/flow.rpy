define KAN_COMMON_06_CARDS = {
    KanChoice.HALLWAY: ("Hallway", "ch01_common_06_hallway"),
    KanChoice.ENTRANCE: ("Entrance", "ch01_common_06_entrance"),
    KanChoice.ROOF: ("Roof", "ch01_common_06_roof"),
}

label ch01_common_06:
    call ch01_common_06_school_ground from _call_ch01_common_06_school_ground
    call expression KAN_COMMON_06_CARDS[kan_story_choices[KanPrompt.COMMON_06]][1] from ch01_common_06_after_visit
    return
