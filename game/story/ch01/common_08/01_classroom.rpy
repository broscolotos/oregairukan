label ch01_common_08_classroom:
    window auto hide
    play sound "audio/sfx/atmospheric/se02_302_school_chime.ogg"
    scene bg classroom day
    show yui school_uniform mid_left happy at kan_ch01_stand(960) zorder 0
    with dissolve
    show head yui school_uniform face_left happy
    voice "audio/voice/01/CMM/08/YUI/yui000.ogg"
    yui "Hikki, want to go to club now?"

    hide head
    voice "audio/voice/01/CMM/08/HA/ha000.ogg"
    hachiman "Yeah, let's make our way there."

    show yui school_uniform mid_center vhappy
    with dissolve
    show head yui school_uniform face_center vhappy
    voice "audio/voice/01/CMM/08/YUI/yui001.ogg"
    yui "Okay! I'll go get my bag!"

    return
