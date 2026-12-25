label ch02_yui_08_arcade:
    window auto hide
    play music "audio/bgm/bgm61_whoever_has_fun_wins_loop.ogg"
    scene bg shopping_arcade day
    show yui coat mid_right happy at kan_ch01_stand(960) zorder 3
    with Fade(0.0, 1.5, 0.5)
    show head yui coat face_right happy
    voice "audio/voice/02/YUI/08/YUI/yui000.ogg"
    yui "So? Where are we going?"

    hide head
    voice "audio/voice/02/YUI/08/HA/ha000.ogg"
    hachiman "About that..." (interact=False)
    $ kan_story_choices[KanPrompt.FINALE.value] = kan_story_cards(KAN_YUI_08_CARDS)

    return
