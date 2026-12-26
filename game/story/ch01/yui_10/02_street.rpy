label ch01_yui_10_street:
    scene bg residential_street night
    show yui coat mid_center happy at kan_ch01_stand(960) zorder 3
    with dissolve
    show head yui coat face_center happy
    voice "audio/voice/01/YUI/10/YUI/yui013.ogg"
    yui "...I'll got this way from here. Bye-bye, Hikki."

    hide head
    voice "audio/voice/01/YUI/10/HA/ha013.ogg"
    hachiman "R-Right... Later."

    play sound "audio/sfx/steps/se00_03_walking_away_2.ogg"
    hide yui
    with dissolve
    hachiman "(I wasn't able to ask her what her bizarre behavior was about...)"

    voice "audio/voice/01/YUI/10/HA/ha015.ogg"
    hachiman "Hah... Time to go home."

    return
