label ch02_common_01_play:
    scene bg clubroom day
    show saki school_uniform mid_left surprised at kan_ch01_stand(960) zorder 3
    with dissolve
    show head saki school_uniform face_left surprised
    voice "audio/voice/02/CMM/01/SAK/sak010.ogg"
    saki "Eh? You're alright with my idea?"

    hide head
    voice "audio/voice/02/CMM/01/HA/ha020.ogg"
    hachiman "Yeah. So many students have done plays. If we do our research, we'll start finding just what we need to prepare and look out for."

    show saki school_uniform mid_left annoyed
    with dissolve
    show head saki school_uniform face_left annoyed
    voice "audio/voice/02/CMM/01/SAK/sak011.ogg"
    saki "Isn't that just you looking for an easy way out?"

    hide head
    voice "audio/voice/02/CMM/01/HA/ha021.ogg"
    hachiman "I prefer efficient way out."

    window auto hide
    hide saki
    with dissolve
    pause 2.0
    return
