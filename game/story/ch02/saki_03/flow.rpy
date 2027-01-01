define KAN_SAKI_IDEA_CARDS = {
    KanChoice.YUKINO_IDEA: ("Yukinoshita's idea", "ch02_saki_03_yukino_idea"),
    KanChoice.YUI_IDEA: ("Yuigahama's idea", "ch02_saki_03_yui_idea"),
    KanChoice.HIRATSUKA_IDEA: ("Hiratsuka-sensei's idea", "ch02_saki_03_hiratsuka_idea"),
}

label ch02_saki_03:
    call ch02_saki_03_clubroom from _call_ch02_saki_03_clubroom
    # All three script ideas get read, in any order; a read one is not offered again.
    while kan_unvisited_route_stops(KanRoute.SAKI, kan_story_visits):
        $ kan_saki_idea = kan_story_cards({
            KanChoice(stop): KAN_SAKI_IDEA_CARDS[stop] for stop in kan_unvisited_route_stops(KanRoute.SAKI, kan_story_visits)
        })
        call expression KAN_SAKI_IDEA_CARDS[kan_saki_idea][1] from ch02_saki_03_after_idea
        $ kan_story_visits.add(kan_saki_idea)
        if len(kan_unvisited_route_stops(KanRoute.SAKI, kan_story_visits)) == 2:
            call ch02_saki_03_between_1 from _call_ch02_saki_03_between_1
        elif len(kan_unvisited_route_stops(KanRoute.SAKI, kan_story_visits)) == 1:
            call ch02_saki_03_between_2 from _call_ch02_saki_03_between_2
    call ch02_saki_03_after from _call_ch02_saki_03_after
    return
