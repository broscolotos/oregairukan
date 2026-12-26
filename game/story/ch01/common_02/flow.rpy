define KAN_COMMON_02_CARDS = {
    KanChoice.HALLWAY: ("In the hallway", "ch01_common_02_shizuka"),
    KanChoice.ENTRANCE: ("At the entrance", "ch01_common_02_entrance"),
    KanChoice.STATION: ("At the station", "ch01_common_02_station"),
}

label ch01_common_02:
    call ch01_common_02_clubroom from _call_ch01_common_02_clubroom
    call ch01_common_02_hallway from _call_ch01_common_02_hallway
    call expression KAN_COMMON_02_CARDS[kan_story_choices[KanPrompt.COMMON_02]][1] from ch01_common_02_after_visit
    call ch01_common_02_meeting from _call_ch01_common_02_meeting
    return
