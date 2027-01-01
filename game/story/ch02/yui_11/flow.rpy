label ch02_yui_11:
    window auto hide
    play music "audio/bgm/bgm42_miracles_are_rare_loop.ogg"
    scene bg event_stage day
    show yui school_uniform mid_center vhappy at kan_ch01_stand(960) zorder 3
    with dissolve
    show head yui school_uniform face_center vhappy
    $ kan_face_at(6.9, "yui happy")
    voice "audio/voice/02/YUI/11/YUK/yui000.ogg"
    yui "Yukinon, thank you... Really, thank you! I'll... go now!"

    hide head
    voice "audio/voice/02/YUI/11/YUK/yuk000.ogg"
    yukino "Alright. Go on."

    play sound "audio/sfx/steps/se00_03_walking_away_2.ogg"
    hide yui
    with dissolve
    "She hugged the chocolate she had made like it was a treasure and ran off of the venue."

    "I watched as her silhouette got smaller and smaller."

    "I thought I would feel a pain in my chest as I watched her run away. But in the end, what I felt was a sense of relief that comes with overcoming that."

    "\"I can't choose, so I will take it all\" she said. Wishing for her happiness, I think."

    "Think that I won't throw away anything important to me either."

    stop sound
    scene bg sky day
    with dissolve
    "I looked down at my own chocolate."

    "It's one that's unbecoming of me. It's a faulty piece that strayed from the recipe and includes all the nuts, caramel and dry fruits I wanted it to include."

    "Slave to love is one expression that came to mind. I smiled as if laughing at myself."

    "Then I bit off a piece of it, and..."

    voice "audio/voice/02/YUI/11/YUK/yuk001.ogg"
    yukino "...It's so bad."

    call kan_eyecatch("blank_a", "hachiman") from ch02_yui_11_eyecatch_hachiman
    return
