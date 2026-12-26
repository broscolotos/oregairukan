label ch01_hiratsuka_05_way_back:
    window auto hide Dissolve(0.5)
    pause 0.3
    stop music fadeout 0.5
    scene black
    with Dissolve(0.5)
    pause 2.1
    play music "audio/bgm/bgm10_see_you_tomorrow_at_dusk_loop.ogg"
    scene bg chiba_station night
    show hiratsuka home mid_center happy at kan_ch01_stand(960) zorder 3
    with Dissolve(0.5)
    window auto show Dissolve(0.5)
    voice "audio/voice/01/SIZ/05/HA/ha041.ogg"
    hachiman "I'll see you later, sensei. Thanks for treating me today. You let me have a really good experience."

    show hiratsuka home mid_center vhappy
    with dissolve
    show head hiratsuka home face_center vhappy
    voice "audio/voice/01/SIZ/05/SIZ/siz040.ogg"
    hiratsuka "I see. Well, I'm glad you enjoyed it."

    hide head
    voice "audio/voice/01/SIZ/05/HA/ha042.ogg"
    hachiman "Should I see you off to somewhere close? Or should I call you a taxi?"

    show hiratsuka home mid_left happy
    with dissolve
    show head hiratsuka home face_left happy
    voice "audio/voice/01/SIZ/05/SIZ/siz041.ogg"
    hiratsuka "No, I'm fine. I can go back home by myself from here. Later, Hikigaya. See you at school."

    hide head
    voice "audio/voice/01/SIZ/05/HA/ha043.ogg"
    hachiman "Yeah, see you. Thanks for today."

    window auto hide Dissolve(0.5)
    play sound "audio/sfx/steps/se00_03_walking_away_2.ogg"
    pause 0.1
    hide hiratsuka
    with Dissolve(0.25)
    pause 0.4
    window auto show Dissolve(0.5)
    voice "audio/voice/01/SIZ/05/HA/ha044.ogg"
    hachiman "「…………」"

    stop sound
    hachiman "(Sensei's walking really straight for being that drunk just now...)"

    hachiman "(No, maybe she just looked drunk to me and she's actually...)"

    hachiman "(Yeah, I'm overthinking things. Say, I guess even she needs liquid courage to do some things...)"

    hachiman "(For example...)"

    window auto hide Dissolve(0.5)
    pause 0.1
    scene ev hiratsuka_bar c
    show flashback zorder 4
    with Fade(0.3, 1.25, 0.55, color="#fff")
    pause 0.2
    window auto show Dissolve(0.5)
    voice "audio/voice/01/SIZ/05/SIZ/siz042.ogg"
    hiratsuka "Come on... With that attitude, I'm worried about your future after next year when I'm not gonna be there anymore..."

    window auto hide Dissolve(0.5)
    scene bg chiba_station night
    with Fade(0.3, 1.3, 0.6, color="#fff")
    pause 0.2
    window auto show Dissolve(0.5)
    hachiman "(Saying things that are hard to say, but have to be said.)"

    hachiman "(Well, in any case...)"

    voice "audio/voice/01/SIZ/05/HA/ha045.ogg"
    hachiman "Adults are so unfair..."

    window auto hide Dissolve(0.5)
    pause 0.2
    stop music fadeout 1.0
    scene black
    with Dissolve(0.5)
    pause 1.5
    return
