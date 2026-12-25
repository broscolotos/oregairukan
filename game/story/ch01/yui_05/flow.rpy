define KAN_YUI_05_CARDS = {
    KanChoice.PLUSH_TOYS: ("Plushie", "ch01_yui_05_plushie"),
    KanChoice.KEYCHAIN: ("Keyholders", "ch01_yui_05_keyholders"),
    KanChoice.SWEETS: ("Candy", "ch01_yui_05_candy"),
}

label ch01_yui_05:
    call ch01_yui_05_attractions from _call_ch01_yui_05_attractions
    call ch01_yui_05_souvenirs from _call_ch01_yui_05_souvenirs
    # All three souvenir corners get visited, in any order; a visited one is not offered again.
    while kan_unvisited_route_stops(KanRoute.YUI, kan_story_visits):
        $ kan_yui_05_stop = kan_story_cards({
            KanChoice(stop): KAN_YUI_05_CARDS[stop] for stop in kan_unvisited_route_stops(KanRoute.YUI, kan_story_visits)
        })
        call expression KAN_YUI_05_CARDS[kan_yui_05_stop][1] from ch01_yui_05_after_stop
        $ kan_story_visits.add(kan_yui_05_stop)
        if len(kan_unvisited_route_stops(KanRoute.YUI, kan_story_visits)) == 2:
            call ch01_yui_05_between_1 from _call_ch01_yui_05_between_1
        elif len(kan_unvisited_route_stops(KanRoute.YUI, kan_story_visits)) == 1:
            call ch01_yui_05_between_2 from _call_ch01_yui_05_between_2
    call ch01_yui_05_after from _call_ch01_yui_05_after
    return
