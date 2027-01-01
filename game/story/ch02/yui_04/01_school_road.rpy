label ch02_yui_04_school_road:
    window auto hide
    play music "audio/bgm/bgm17_unusually_lively_loop.ogg"
    scene bg school_road evening
    show yukino school_uniform mid_right pout at kan_ch01_stand(552) zorder 3
    show yui school_uniform mid_center happy at kan_ch01_stand(1368) zorder 2
    with dissolve
    voice "audio/voice/02/YUI/04/HA/ha000.ogg"
    hachiman "Yuigahama's chocolate was surprisingly good."

    show yui school_uniform mid_left vhappy
    with dissolve
    show head yui school_uniform face_left vhappy
    $ kan_face_at(3.2, "yui happy")
    voice "audio/voice/02/YUI/04/YUI/yui000.ogg"
    show yui speaking
    yui "Ehehe... That was just me following the recipe though."
    show yui -speaking

    show yukino school_uniform mid_right vhappy
    with dissolve
    show head yukino school_uniform face_right vhappy
    voice "audio/voice/02/YUI/04/YUK/yuk000.ogg"
    yukino "Being able to follow a recipe is plenty of progress. It was really good."

    show head yui school_uniform face_left happy
    voice "audio/voice/02/YUI/04/YUI/yui001.ogg"
    yui "T-Thanks. I feel confident when I hear you say that."

    show yukino school_uniform mid_center pout
    with dissolve
    show head yukino school_uniform face_center pout
    voice "audio/voice/02/YUI/04/YUK/yuk001.ogg"
    yukino "Now we just have to work on the appearance. Well, there's still time until the day of the event, so I think you'll get the hang of that if you just practice."

    show yui school_uniform mid_left pout
    with dissolve
    show head yui school_uniform face_left pout
    voice "audio/voice/02/YUI/04/YUI/yui002.ogg"
    yui "I-I'll do my best!"

    show yukino school_uniform mid_center vhappy
    with dissolve
    show head yukino school_uniform face_center vhappy
    voice "audio/voice/02/YUI/04/YUK/yuk002.ogg"
    yukino "Of course, and form making is pretty distinct from cooking, so I think you should be able to get better quick, Yuigahama-san."

    show yui school_uniform mid_center pout
    with dissolve
    show head yui school_uniform face_center pout
    voice "audio/voice/02/YUI/04/YUI/yui003.ogg"
    yui "...Huh? Wasn't there a somewhat disrespectful nuance in how you said that?"

    hide head
    voice "audio/voice/02/YUI/04/HA/ha001.ogg"
    hachiman "It wasn't somewhat, it was blatantly disrespectful..."

    hachiman "(She didn't say it out loud, but she still thinks Yuigahama's cooking should be considered dangerous...)"

    scene bg school_road evening at kan_cam(1.5, 586.7, 113.3)
    show yukino school_uniform mid_left pout at kan_ch01_stand(960) zorder 3
    with Fade(0.5, 2.3, 0.5)
    show head yukino school_uniform face_left pout
    voice "audio/voice/02/YUI/04/YUK/yuk003.ogg"
    yukino "I'll be leaving you two now."

    show head yui school_uniform face_left happy
    voice "audio/voice/02/YUI/04/YUI/yui004.ogg"
    yui "Okay. Thank you so much for today, Yukinon."

    show yukino school_uniform mid_left vhappy
    with dissolve
    show head yukino school_uniform face_left vhappy
    voice "audio/voice/02/YUI/04/YUK/yuk004.ogg"
    yukino "You're welcome. I'll see you tomorrow."

    hide head
    voice "audio/voice/02/YUI/04/HA/ha003.ogg"
    hachiman "See ya."

    play sound "audio/sfx/steps/se00_03_walking_away_2.ogg"
    scene bg school_road evening
    show yui school_uniform mid_center happy at kan_ch01_stand(960) zorder 3
    with dissolve
    voice "audio/voice/02/YUI/04/HA/ha004.ogg"
    hachiman "...Let's go too."

    show head yui school_uniform face_center happy
    voice "audio/voice/02/YUI/04/YUI/yui005.ogg"
    yui "...Yeah. Oh, Hikki?"

    stop sound
    hide head
    voice "audio/voice/02/YUI/04/HA/ha005.ogg"
    hachiman "Hm?"

    show yui school_uniform mid_right happy
    with dissolve
    show head yui school_uniform face_right happy
    voice "audio/voice/02/YUI/04/YUI/yui006.ogg"
    yui "Can we take a little detour?"

    return
