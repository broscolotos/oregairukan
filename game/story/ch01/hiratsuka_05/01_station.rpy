label ch01_hiratsuka_05_station:
    window auto hide
    window auto hide Dissolve(0.5)
    scene black
    pause 1.5
    scene bg sky evening
    with Dissolve(0.5)
    pause 2.4
    scene bg chiba_station evening
    show hiratsuka home mid_center happy at kan_ch01_stand(960) zorder 3
    with Dissolve(0.5)
    show head hiratsuka home face_center happy
    pause 0.2
    window auto show Dissolve(0.5)
    voice "audio/voice/01/SIZ/05/SIZ/siz000.ogg"
    hiratsuka "Well, we're running out of time to dally around. We should get going."

    hide head
    voice "audio/voice/01/SIZ/05/HA/ha000.ogg"
    hachiman "Is the restaurant close?"

    show head hiratsuka home face_center happy
    voice "audio/voice/01/SIZ/05/SIZ/siz001.ogg"
    hiratsuka "Sure. We won't be walking too much, don't worry. Follow me."

    return
