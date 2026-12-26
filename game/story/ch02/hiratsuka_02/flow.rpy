define KAN_HIRATSUKA_02_CARDS = {
    KanChoice.SCHOOL_HALLWAY: ("Hallway", "ch02_hiratsuka_02_hallway"),
    KanChoice.SCHOOLYARD: ("Athletic Field", "ch02_hiratsuka_02_school_ground"),
    KanChoice.SCHOOL_BUILDING_FRONT: ("In front of the school", "ch02_hiratsuka_02_school_entrance"),
}

label ch02_hiratsuka_02:
    call ch02_hiratsuka_02_clubroom from _call_ch02_hiratsuka_02_clubroom
    call ch02_hiratsuka_02_student_council_room from _call_ch02_hiratsuka_02_student_council_room
    call ch02_hiratsuka_02_clubroom_return from _call_ch02_hiratsuka_02_clubroom_return
    # All three places get visited, in any order; a visited one is not offered again.
    while kan_unvisited_route_stops(KanRoute.HIRATSUKA, kan_story_visits):
        $ kan_hiratsuka_02_stop = kan_story_cards({
            KanChoice(stop): KAN_HIRATSUKA_02_CARDS[stop] for stop in kan_unvisited_route_stops(KanRoute.HIRATSUKA, kan_story_visits)
        })
        call expression KAN_HIRATSUKA_02_CARDS[kan_hiratsuka_02_stop][1] from ch02_hiratsuka_02_after_stop
        $ kan_story_visits.add(kan_hiratsuka_02_stop)
        if len(kan_unvisited_route_stops(KanRoute.HIRATSUKA, kan_story_visits)) == 2:
            call ch02_hiratsuka_02_between_1 from _call_ch02_hiratsuka_02_between_1
        elif len(kan_unvisited_route_stops(KanRoute.HIRATSUKA, kan_story_visits)) == 1:
            call ch02_hiratsuka_02_between_2 from _call_ch02_hiratsuka_02_between_2
    call ch02_hiratsuka_02_evening from _call_ch02_hiratsuka_02_evening
    return
