# Only bowling is in the footage, so the labels of the other two do not exist yet and their cards stay disabled.
define KAN_HIRATSUKA_03_CARDS = {
    KanChoice.KARAOKE: ("Karaoke", "ch01_hiratsuka_04_karaoke"),
    KanChoice.BOWLING: ("Bowling", "ch01_hiratsuka_04_bowling"),
    KanChoice.DARTS: ("Darts", "ch01_hiratsuka_04_darts"),
}

label ch01_hiratsuka_03:
    call ch01_hiratsuka_03_station from _call_ch01_hiratsuka_03_station
    call ch01_hiratsuka_03_ramen_shop from _call_ch01_hiratsuka_03_ramen_shop
    call ch01_hiratsuka_03_after_lunch from _call_ch01_hiratsuka_03_after_lunch
    return
