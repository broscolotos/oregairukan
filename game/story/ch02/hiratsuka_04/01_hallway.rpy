label ch02_hiratsuka_04_hallway:
    window auto hide
    play ambient "audio/sfx/large-group/se05_03l_venue_crowd_loop.ogg" loop
    scene bg school_hallway day
    with Dissolve(0.6)
    voice "audio/voice/02/SIZ/04/HA/ha000.ogg"
    hachiman "「…………」"

    hachiman "(It's lunch break, but I don't really have an appetite... Guess I'll go with a nutritional jelly...)"

    hachiman "(I've got a lot of work to get done today and eating a jelly will save me some time anyway, so it works... out...)"

    window auto hide Dissolve(0.1)
    show bg school_hallway day at kan_cam_pan(1.0, 0, 0, 1.5, 386.7, 286.7, 0.3)
    pause 0.2
    scene black
    with Dissolve(0.2)
    pause 0.7
    scene bg school_hallway day
    with Dissolve(0.5)
    hachiman "(What the hell? My vision's kind of...)"

    return
