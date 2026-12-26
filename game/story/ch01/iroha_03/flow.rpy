define KAN_IROHA_03_CARDS = {
    KanChoice.SEAFOOD_RESTAURANT: ("Seafood restaurant", "ch01_iroha_03_seafood"),
    KanChoice.PANCAKE_SHOP: ("Pancake shop", "ch01_iroha_03_pancakes"),
    KanChoice.BEAUTY_SALON: ("Beauty Salon", "ch01_iroha_03_salon"),
}

label ch01_iroha_03:
    call ch01_iroha_03_station from _call_ch01_iroha_03_station
    call ch01_iroha_03_harbor from _call_ch01_iroha_03_harbor
    # All three places get visited, in any order; a visited one is not offered again.
    while kan_unvisited_route_stops(KanRoute.IROHA, kan_story_visits):
        $ kan_iroha_03_stop = kan_story_cards({
            KanChoice(stop): KAN_IROHA_03_CARDS[stop] for stop in kan_unvisited_route_stops(KanRoute.IROHA, kan_story_visits)
        })
        call expression KAN_IROHA_03_CARDS[kan_iroha_03_stop][1] from ch01_iroha_03_after_stop
        $ kan_story_visits.add(kan_iroha_03_stop)
        if len(kan_unvisited_route_stops(KanRoute.IROHA, kan_story_visits)) == 2:
            call ch01_iroha_03_between_1 from _call_ch01_iroha_03_between_1
        elif len(kan_unvisited_route_stops(KanRoute.IROHA, kan_story_visits)) == 1:
            call ch01_iroha_03_between_2 from _call_ch01_iroha_03_between_2
    call ch01_iroha_03_flower_shop from _call_ch01_iroha_03_flower_shop
    return
