label ch01_hiratsuka_04_evening:
    window auto hide Dissolve(0.5)
    stop music fadeout 1.0
    scene black
    with Dissolve(1.0)
    pause 2.1
    play music "audio/bgm/bgm60_hiratsuka_wreathed_in_smoke_loop.ogg"
    scene bg chiba_station evening
    show hiratsuka home mid_center vhappy at kan_ch01_stand(960) zorder 3
    with Dissolve(0.5)
    show head hiratsuka home face_center vhappy
    window auto show Dissolve(0.5)
    voice "audio/voice/01/SIZ/04/SIZ/siz070.ogg"
    hiratsuka "That was a great way to kill some time and help for digestion. Ah, I feel great."

    hide head
    voice "audio/voice/01/SIZ/04/HA/ha067.ogg"
    hachiman "「…………」"

    show hiratsuka home mid_center happy
    with dissolve
    show head hiratsuka home face_center happy
    voice "audio/voice/01/SIZ/04/SIZ/siz071.ogg"
    hiratsuka "Hm? What's wrong, Hikigaya? Winning is always a matter of being in the right place at the right time. You lost, but there's no need to feel down, okay?"

    hide head
    voice "audio/voice/01/SIZ/04/HA/ha068.ogg"
    hachiman "You look awfully proud for having engaged in awfully rough play to beat me..."

    show hiratsuka home mid_left happy
    with dissolve
    show head hiratsuka home face_left happy
    voice "audio/voice/01/SIZ/04/SIZ/siz072.ogg"
    hiratsuka "Remember this, Hikigaya. Being unfair is an adult's privilege."

    hide head
    voice "audio/voice/01/SIZ/04/HA/ha069.ogg"
    hachiman "You try and make it sound cool, but that was just childish..."

    window auto hide Dissolve(0.5)
    scene black
    with Dissolve(0.5)
    pause 2.0
    return
