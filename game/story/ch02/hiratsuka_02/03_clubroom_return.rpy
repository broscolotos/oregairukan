label ch02_hiratsuka_02_clubroom_return:
    play sound "audio/sfx/doors/se04_307_club_door_open.ogg"
    window auto hide Dissolve(0.4)
    scene bg clubroom day
    show yui school_uniform mid_center happy at kan_ch01_stand(960) zorder 3
    with Fade(0.45, 2.0, 0.45)
    show head yui school_uniform face_center happy
    pause 0.2
    window auto show Dissolve(0.4)
    voice "audio/voice/02/SIZ/02/YUI/yui002.ogg"
    yui "Ah, Hikki, welcome back!"

    stop sound
    hide head
    voice "audio/voice/02/SIZ/02/HA/ha028.ogg"
    hachiman "I'm back."

    window auto hide Dissolve(0.4)
    hide yui
    with Dissolve(0.3)
    pause 1.3
    scene bg clubroom day
    show yukino school_uniform mid_right pout at kan_ch01_stand(552) zorder 3
    show yui school_uniform mid_center happy at kan_ch01_stand(1368) zorder 2
    with Dissolve(0.3)
    show head yukino school_uniform face_right pout
    window auto show Dissolve(0.4)
    voice "audio/voice/02/SIZ/02/YUK/yuk001.ogg"
    yukino "Hikigaya-kun. I've finished gathering the schedule for the stage events like you asked."

    hide head
    voice "audio/voice/02/SIZ/02/HA/ha029.ogg"
    hachiman "Thank you. I was just thinking of fixing up the script, so it'll be good reference to look at it."

    show yui school_uniform mid_center pout
    with dissolve
    show head yui school_uniform face_center pout
    voice "audio/voice/02/SIZ/02/YUI/yui003.ogg"
    yui "The script? I think it was Iroha-chan that was in charge of that, right? Why are you taking it over, Hikki?"

    hide head
    voice "audio/voice/02/SIZ/02/HA/ha030.ogg"
    hachiman "She has a bunch of things at the student council to take care of herself. I think it's better people with more free time take over."

    show yukino school_uniform mid_right happy
    with dissolve
    show head yukino school_uniform face_right happy
    voice "audio/voice/02/SIZ/02/YUK/yuk002.ogg"
    yukino "Right now, you don't look free to me in any sense of the word."

    hide head
    voice "audio/voice/02/SIZ/02/HA/ha031.ogg"
    hachiman "I might not look like it, but I am. Let me see the schedule."

    show yukino school_uniform mid_right frown
    with dissolve
    show head yukino school_uniform face_right frown
    voice "audio/voice/02/SIZ/02/YUK/yuk003.ogg"
    yukino "S-Sure..."

    play sound "audio/sfx/interactions/se01_312_mouse_click.ogg"
    window auto hide Dissolve(0.4)
    pause 0.6
    scene bg clubroom day at kan_cam(2, 350, 180)
    with Dissolve(0.5)
    hide head
    pause 0.9
    window auto show Dissolve(0.4)
    voice "audio/voice/02/SIZ/02/HA/ha032.ogg"
    hachiman "It's like you'd expect. There's so much participants and company PR to take into account, but they've made it fit the bill for the festival."

    show head yukino school_uniform face_right vhappy
    voice "audio/voice/02/SIZ/02/YUK/yuk004.ogg"
    yukino "I just used the list Yuigahama-san compiled, so it wasn't much work to do. Thank you, Yuigahama-san."

    show head yui school_uniform face_center vhappy
    voice "audio/voice/02/SIZ/02/YUI/yui004.ogg"
    yui "Ehehe, come on, I didn't do much. I just copied the list from the e-mail."

    hide head
    voice "audio/voice/02/SIZ/02/HA/ha033.ogg"
    hachiman "Well, whatever the case may be, we've saved some time. Thanks... Hm?"

    window auto hide Dissolve(0.4)
    pause 1.9
    scene bg clubroom day
    show yukino school_uniform mid_center frown at kan_ch01_stand(552) zorder 3
    show yui school_uniform mid_center pout at kan_ch01_stand(1368) zorder 2
    with Dissolve(0.3)
    show head yui school_uniform face_center pout
    window auto show Dissolve(0.4)
    voice "audio/voice/02/SIZ/02/YUI/yui005.ogg"
    yui "Hikki?"

    show head yukino school_uniform face_center frown
    voice "audio/voice/02/SIZ/02/YUK/yuk005.ogg"
    yukino "Did you find a careless mistake?"

    hide head
    voice "audio/voice/02/SIZ/02/HA/ha034.ogg"
    hachiman "No..."

    hachiman "(I'm not just seeing things...)"

    voice "audio/voice/02/SIZ/02/HA/ha035.ogg"
    hachiman "Yuigahama. Are these all the companies that were on the list? I feel like two or three are missing..."

    show yui school_uniform mid_center surprised
    with dissolve
    show head yui school_uniform face_center surprised
    $ kan_face_at(3.5, "yui pout")
    voice "audio/voice/02/SIZ/02/YUI/yui006.ogg"
    show yui speaking
    yui "Eh? No way... Wait a second, okay? Um..."
    show yui -speaking

    show yui school_uniform mid_left pout
    with dissolve
    show head yui school_uniform face_left pout
    voice "audio/voice/02/SIZ/02/YUI/yui007.ogg"
    yui "They are missing! The sweetshop and the clothing store we contacted yesterday aren't here!"

    show yukino school_uniform mid_center pout
    with dissolve
    show head yukino school_uniform face_center pout
    voice "audio/voice/02/SIZ/02/YUK/yuk006.ogg"
    yukino "It can't be helped. Yuigahama-san. Can you give me the data? I'll look over the whole thing again and correct it."

    show yui school_uniform mid_left sad
    with dissolve
    show head yui school_uniform face_left sad
    voice "audio/voice/02/SIZ/02/YUI/yui008.ogg"
    yui "S-Sorry, Yukinon..."

    show yukino school_uniform mid_center vhappy
    with dissolve
    show head yukino school_uniform face_center vhappy
    voice "audio/voice/02/SIZ/02/YUK/yuk007.ogg"
    yukino "Don't worry about it. Everybody makes mistakes."

    show yukino school_uniform mid_right pout
    with dissolve
    show head yukino school_uniform face_right pout
    voice "audio/voice/02/SIZ/02/YUK/yuk008.ogg"
    yukino "So with that said, Hikigaya-kun, can you wait a bit more?"

    hide head
    voice "audio/voice/02/SIZ/02/HA/ha036.ogg"
    hachiman "Well, I'll have to give it a last check-over anyway, so I'll compile the list and correct it. I was planning on giving you something else to work on too, Yukinoshita."

    show yui school_uniform mid_left pout
    with dissolve
    show head yui school_uniform face_left pout
    voice "audio/voice/02/SIZ/02/YUI/yui009.ogg"
    yui "Eh? But..."

    hide head
    voice "audio/voice/02/SIZ/02/HA/ha037.ogg"
    hachiman "We're missing only two, right? So it won't take that much time. Leave it to me, will you?"

    show head yui school_uniform face_left pout
    voice "audio/voice/02/SIZ/02/YUI/yui010.ogg"
    yui "What do we do, Yukinon?"

    show yukino school_uniform mid_right frown
    with dissolve
    show head yukino school_uniform face_right frown
    voice "audio/voice/02/SIZ/02/YUK/yuk009.ogg"
    yukino "I don't really mind..."

    hide head
    voice "audio/voice/02/SIZ/02/HA/ha038.ogg"
    hachiman "Send the data over then."

    show yukino school_uniform mid_right stare
    with dissolve
    show head yukino school_uniform face_right stare
    voice "audio/voice/02/SIZ/02/YUK/yuk010.ogg"
    yukino "Alright."

    hide head
    voice "audio/voice/02/SIZ/02/HA/ha039.ogg"
    hachiman "And Yuigahama, I'm counting on you to help Yukinoshita."

    show yui school_uniform mid_center pout
    with dissolve
    show head yui school_uniform face_center pout
    voice "audio/voice/02/SIZ/02/YUI/yui011.ogg"
    yui "O-Okay..."

    show yukino school_uniform mid_right pout
    with dissolve
    show head yukino school_uniform face_right pout
    voice "audio/voice/02/SIZ/02/YUK/yuk011.ogg"
    yukino "Let's go to Hiratsuka-sensei then, Yuigahama-san."

    show head yui school_uniform face_center pout
    voice "audio/voice/02/SIZ/02/YUI/yui012.ogg"
    yui "Alright. Hikki, don't... overdo it, okay?"

    hide head
    voice "audio/voice/02/SIZ/02/HA/ha040.ogg"
    hachiman "Yeah, I got it."

    show yukino school_uniform mid_right stare
    with dissolve
    show head yukino school_uniform face_right stare
    voice "audio/voice/02/SIZ/02/YUK/yuk012.ogg"
    yukino "「…………」"

    play sound "audio/sfx/doors/se04_307_club_door_open.ogg"
    window auto hide Dissolve(0.4)
    scene bg clubroom day at kan_cam(1.5, 320, 113.3)
    with Fade(0.5, 2.4, 0.4)
    hide head
    pause 0.3
    window auto show Dissolve(0.4)
    hachiman "(Fuh... This about does it for the script fixes and the schedule.)"

    hachiman "(The list from the leasing partners I got from Totsuka is still on hold and there's still some things I was planning on doing myself, but...)"

    hachiman "(As you'd expect, my mind's jammed up right now, so I'll go for a walk for a change of pace.)" (interact=False)

    return
