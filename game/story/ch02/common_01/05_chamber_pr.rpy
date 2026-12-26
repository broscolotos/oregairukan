label ch02_common_01_chamber_pr:
    window auto hide Dissolve(0.4)
    pause 1.5
    scene bg clubroom day
    show hiratsuka school_uniform mid_left happy at kan_ch01_stand(960) zorder 3
    with Dissolve(0.5)
    show head hiratsuka school_uniform face_left happy
    pause 0.2
    window auto show Dissolve(0.4)
    voice "audio/voice/02/CMM/01/SIZ/siz017.ogg"
    hiratsuka "Oh? You're going with what I suggested?"

    hide head
    voice "audio/voice/02/CMM/01/HA/ha022.ogg"
    hachiman "I picked it because it's the same as what I proposed, directionally speaking."

    voice "audio/voice/02/CMM/01/HA/ha023.ogg"
    hachiman "Let's make the CC and it's partner companies as happy as can be. That way they won't be able to ignore the school."

    show hiratsuka school_uniform mid_center unimpressed
    with dissolve
    show head hiratsuka school_uniform face_center unimpressed
    voice "audio/voice/02/CMM/01/SIZ/siz018.ogg"
    hiratsuka "... You're seriously Machiavellian."

    hide head
    window auto hide Dissolve(0.4)
    pause 0.3
    hide hiratsuka
    with Dissolve(0.3)
    return
