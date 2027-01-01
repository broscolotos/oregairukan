# One zoo animal gets visited; only the red panda keeps the bad ending open.
define KAN_SAKI_03_CARDS = {
    KanChoice.CHEETAH: ("Cheetah", "ch01_saki_03_cheetah"),
    KanChoice.RED_PANDA: ("Red Panda", "ch01_saki_03_red_panda"),
    KanChoice.SLOTH: ("Sloth", "ch01_saki_03_sloth"),
}

label ch01_saki_03:
    call ch01_saki_03_arrival from _call_ch01_saki_03_arrival
    call expression KAN_SAKI_03_CARDS[kan_story_choices[KanPrompt.ZOO_ANIMAL]][1] from ch01_saki_03_after_choice
    call ch01_saki_03_after from _call_ch01_saki_03_after
    return
