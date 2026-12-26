label ch02_hiratsuka_02_evening:
    stop music fadeout 0.4
    window auto hide Dissolve(0.4)
    scene bg clubroom evening
    with Fade(0.5, 1.1, 0.5)
    pause 0.3
    window auto show Dissolve(0.4)
    voice "audio/voice/02/SIZ/02/HA/ha073.ogg"
    hachiman "Alright, let's get a bit more done..."

    window auto hide Dissolve(0.5)
    scene black
    with Dissolve(0.5)
    pause 2.2
    return
