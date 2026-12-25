label ch01_iroha_03_between_1:
    stop music fadeout 0.5
    scene black
    with Dissolve(0.5)
    pause 1.3
    play music "audio/bgm/bgm61_whoever_has_fun_wins_loop.ogg"
    scene bg family_restaurant day
    with Dissolve(0.5)
    hachiman "(Now, where do we gather material next?)" (interact=False)

    return
