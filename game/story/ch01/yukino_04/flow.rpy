define KAN_YUKINO_04_CARDS = {
    KanChoice.PANSAN_SHOOTING_PARTY: ("パンさんのシューティングパーティ", "ch01_yukino_04_pansan"),
    KanChoice.COFFEE_CUPS: ("コーヒーカップ", "ch01_yukino_04_coffee_cups"),
    KanChoice.HAUNTED_HOUSE: ("ホラーハウス", "ch01_yukino_04_haunted_house"),
}

label ch01_yukino_04:
    call ch01_yukino_04_arrival from _call_ch01_yukino_04_arrival
    # All three attractions get visited, in any order; a visited one is not offered again.
    while kan_unvisited_route_stops(KanRoute.YUKINO, kan_story_visits):
        $ kan_yukino_04_stop = kan_story_cards({
            KanChoice(stop): KAN_YUKINO_04_CARDS[stop] for stop in kan_unvisited_route_stops(KanRoute.YUKINO, kan_story_visits)
        })
        call expression KAN_YUKINO_04_CARDS[kan_yukino_04_stop][1] from ch01_yukino_04_after_stop
        $ kan_story_visits.add(kan_yukino_04_stop)
        if len(kan_unvisited_route_stops(KanRoute.YUKINO, kan_story_visits)) == 2:
            call ch01_yukino_04_between_1 from _call_ch01_yukino_04_between_1
        elif len(kan_unvisited_route_stops(KanRoute.YUKINO, kan_story_visits)) == 1:
            call ch01_yukino_04_between_2 from _call_ch01_yukino_04_between_2
    call ch01_yukino_04_after from _call_ch01_yukino_04_after
    return
