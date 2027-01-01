label ch02_yui_05_clubroom:
    window auto hide
    play music "audio/bgm/bgm08_morning_comes_over_them_loop.ogg"
    scene bg clubroom day
    show yukino school_uniform mid_right pout at kan_ch01_stand(960) zorder 3
    with Fade(0.5, 3.0, 0.5)
    show head yukino school_uniform face_right pout
    voice "audio/voice/02/YUI/05/YUK/yuk000.ogg"
    yukino "Hikigaya-kun, I want to confirm the map of the venue, so could you lend me your files?"

    hide head
    voice "audio/voice/02/YUI/05/HA/ha000.ogg"
    hachiman "Sure thing. Is something wrong with the venue?"

    show yukino school_uniform mid_center pout
    with dissolve
    show head yukino school_uniform face_center pout
    voice "audio/voice/02/YUI/05/YUK/yuk001.ogg"
    yukino "I wanted to rethink our layout on the day of. The flow of traffic from the entrance could be improved."

    hide head
    hachiman "(After that, we became busy with preparation for the event.)"

    hachiman "(And I'm glad Yuigahama's more back to her former self than before, but...)"

    play sound "audio/sfx/doors/se04_307_club_door_open.ogg"
    show yui school_uniform mid_right vhappy at kan_ch01_stand(552) zorder 3
    show yukino school_uniform mid_center pout at kan_ch01_stand(1368) zorder 2
    with dissolve
    show head yui school_uniform face_right vhappy
    voice "audio/voice/02/YUI/05/YUI/yui000.ogg"
    yui "Yahallo, Yukinon!"

    stop sound
    show yukino school_uniform mid_left frown
    with dissolve
    show head yukino school_uniform face_left frown
    voice "audio/voice/02/YUI/05/YUK/yuk002.ogg"
    yukino "...Yuigahama-san, you shouldn't shout when you enter."

    show yui school_uniform mid_right happy
    with dissolve
    show head yui school_uniform face_right happy
    voice "audio/voice/02/YUI/05/YUI/yui001.ogg"
    yui "But we're so close to the event! And we're doing our best! It's exciting!"

    show yui school_uniform mid_center pout
    with dissolve
    show head yui school_uniform face_center pout
    $ kan_face_at(1.1, "yui happy")
    voice "audio/voice/02/YUI/05/YUI/yui002.ogg"
    show yui speaking
    yui "Ah... You too, Hikki. Yahallo."
    show yui -speaking

    hide head
    voice "audio/voice/02/YUI/05/HA/ha001.ogg"
    hachiman "H-Hey..."

    show yukino school_uniform mid_left stare
    with dissolve
    show head yukino school_uniform face_left stare
    voice "audio/voice/02/YUI/05/YUK/yuk003.ogg"
    yukino "「…………」"

    show yui school_uniform mid_right happy
    with dissolve
    show head yui school_uniform face_right happy
    voice "audio/voice/02/YUI/05/YUI/yui003.ogg"
    yui "M-More importantly... what are you two doing?"

    show yukino school_uniform mid_center pout
    with dissolve
    show head yukino school_uniform face_center pout
    voice "audio/voice/02/YUI/05/YUK/yuk004.ogg"
    yukino "I'm rethinking our layout for the event. Hikigaya-kun's just doing grunt work."

    hide head
    voice "audio/voice/02/YUI/05/HA/ha002.ogg"
    hachiman "The phrasing... I mean, I am just organizing documents, so I guess she's right."

    show head yukino school_uniform face_center pout
    voice "audio/voice/02/YUI/05/YUK/yuk005.ogg"
    yukino "Then I see no problem."

    show head yui school_uniform face_right happy
    voice "audio/voice/02/YUI/05/YUI/yui004.ogg"
    yui "A-Ahaha... I'll help with something too!"

    show yukino school_uniform mid_center vhappy
    with dissolve
    show head yukino school_uniform face_center vhappy
    voice "audio/voice/02/YUI/05/YUK/yuk006.ogg"
    yukino "Let's see... Could you wait a minute? I'll think of something that can be left to you, Yuigahama-san."

    show yui school_uniform mid_center surprised
    with dissolve
    show head yui school_uniform face_center surprised
    voice "audio/voice/02/YUI/05/YUI/yui005.ogg"
    yui "The way you said that sounds really mean!?"

    hide head
    "This has been the vibe in the Service Club since Yuigahama talked to me on our way back."

    "Basically, the usual. No hiccups, no problems. The usual."

    "So there's no issue. That's what I thought."

    play sound "audio/sfx/doors/se04_307_club_door_open.ogg"
    scene bg clubroom day at kan_cam(1.5, 13.33, 113.3)
    show iroha school_uniform mid_right happy at kan_ch01_stand(960) zorder 3
    with dissolve
    show head iroha school_uniform face_right happy
    voice "audio/voice/02/YUI/05/IR/ir000.ogg"
    iroha "I'm coming in~"

    show head yui school_uniform face_left vhappy
    voice "audio/voice/02/YUI/05/YUI/yui006.ogg"
    yui "Yahallo, Iroha-chan!"

    show iroha school_uniform mid_center happy
    with dissolve
    show head iroha school_uniform face_center happy
    voice "audio/voice/02/YUI/05/IR/ir001.ogg"
    iroha "Hi! Oh, senpai! What happened with the equipment I asked you for?"

    hide head
    voice "audio/voice/02/YUI/05/HA/ha003.ogg"
    hachiman "Oh, it just came a little while ago. My bad, I forgot to bring it to you."

    show iroha school_uniform mid_center sad
    with dissolve
    show head iroha school_uniform face_center sad
    $ kan_face_at(2.6, "iroha happy")
    voice "audio/voice/02/YUI/05/IR/ir002.ogg"
    show iroha speaking
    iroha "Yeah, bad is right... So? Where did you leave it?"
    show iroha -speaking

    scene bg clubroom day
    show yui school_uniform mid_center happy at kan_ch01_stand(552) zorder 3
    show yukino school_uniform mid_left pout at kan_ch01_stand(1368) zorder 2
    with dissolve
    show head yukino school_uniform face_left pout
    voice "audio/voice/02/YUI/05/YUK/yuk007.ogg"
    yukino "The assorted equipment was..."

    show head yui school_uniform face_center happy
    voice "audio/voice/02/YUI/05/YUI/yui007.ogg"
    yui "Oh, that box over there? It still hasn't been opened."

    hide head
    voice "audio/voice/02/YUI/05/HA/ha004.ogg"
    hachiman "That would be the one."

    show yui school_uniform mid_left happy
    with dissolve
    show head yui school_uniform face_left happy
    voice "audio/voice/02/YUI/05/YUI/yui008.ogg"
    yui "Okay! We should take this to the student council room, right? I have nothing to do right now, so I'll bring it over. Here we go..."

    hide head
    voice "audio/voice/02/YUI/05/HA/a.ogg"
    hachiman "Wait, Yuigahama, that box is pretty heavy--"

    show yui school_uniform mid_left surprised
    show yukino school_uniform mid_left surprised
    with dissolve
    show head yui school_uniform face_left surprised
    voice "audio/voice/02/YUI/05/YUI/yui009.ogg"
    yui "Eh? W-Woah!"

    play sound "audio/sfx/interactions/se01_13_chair_sit.ogg"
    scene bg clubroom day at kan_cam(1.5, 320, 113.3)
    show yui school_uniform near_center surprised at kan_ch01_stand(960) zorder 3
    with dissolve
    hide head
    voice "audio/voice/02/YUI/05/HA/ha006.ogg"
    hachiman "That was close..."

    show yui school_uniform near_center blush
    with dissolve
    show head yui school_uniform face_center blush
    voice "audio/voice/02/YUI/05/YUI/yui010.ogg"
    yui "...T-Thanks."

    hide head
    voice "audio/voice/02/YUI/05/HA/ha007.ogg"
    hachiman "I told you to be careful since it's heavy..."

    "When I looked up, Yuigahama's face was right there."

    "Her big eyes, her long eyelashes and the soft scent of her shampoo made my heart skip a beat."

    voice "audio/voice/02/YUI/05/HA/ha008.ogg"
    hachiman "「…………」"

    show head yui school_uniform face_center blush
    voice "audio/voice/02/YUI/05/YUI/yui011.ogg"
    yui "「…………」"

    scene bg clubroom day at kan_cam(1.5, 13.33, 113.3)
    show iroha school_uniform mid_right worried at kan_ch01_stand(960) zorder 3
    with dissolve
    show head iroha school_uniform face_right worried
    voice "audio/voice/02/YUI/05/IR/ir003.ogg"
    iroha "...Um~? Could you two not gaze in each others eyes and bring the box over here already?"

    scene bg clubroom day
    show yui school_uniform mid_left surprised at kan_ch01_stand(960) zorder 3
    with dissolve
    show head yui school_uniform face_left surprised
    voice "audio/voice/02/YUI/05/YUI/yui012.ogg"
    yui "We're not \"gazing in each others eyes\"!? What are you saying, Iroha-chan!?"

    hide head
    voice "audio/voice/02/YUI/05/HA/ha009.ogg"
    hachiman "Wait, don't just let go all of a sudden! This is heavier than I thought!"

    show yui school_uniform mid_center surprised
    with dissolve
    show head yui school_uniform face_center surprised
    voice "audio/voice/02/YUI/05/YUI/yui013.ogg"
    yui "Oh, sorry, Hikki! Are you okay?"

    hide head
    voice "audio/voice/02/YUI/05/HA/ha010.ogg"
    hachiman "Y-Yeah... Other than my back..."

    show yui school_uniform mid_center pout
    with dissolve
    show head yui school_uniform face_center pout
    voice "audio/voice/02/YUI/05/YUI/yui014.ogg"
    yui "A-Anyway, this has to be taken to the Student Council room, right? Take a break, Hikki!"

    hide head
    voice "audio/voice/02/YUI/05/HA/ha011.ogg"
    hachiman "N-No, it's fine. I'll bring it over there, so please organize the documents we have."

    show head iroha school_uniform face_left sad
    voice "audio/voice/02/YUI/05/IR/ir004.ogg"
    iroha "「…………」"

    scene bg clubroom day at kan_cam(1.5, 13.33, 113.3)
    with dissolve
    hide head
    voice "audio/voice/02/YUI/05/HA/ha012.ogg"
    hachiman "Al-right. I'm going then."

    show head yukino school_uniform face_left vhappy
    voice "audio/voice/02/YUI/05/YUK/yuk008.ogg"
    yukino "Sure, be careful. If you start falling down the stairs, make sure to protect the equipment with your life."

    hide head
    voice "audio/voice/02/YUI/05/HA/ha013.ogg"
    hachiman "At least pretend to be worried about me..."

    return
