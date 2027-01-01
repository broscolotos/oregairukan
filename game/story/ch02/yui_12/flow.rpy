label ch02_yui_12:
    window auto hide
    play music "audio/bgm/bgm66_all_i_can_do_is_wish_loop.ogg"
    scene bg event_stage evening
    with dissolve
    "After finishing my job, I found a bench in the corner of the venue and sat down."

    voice "audio/voice/02/YUI/12/HA/ha000.ogg"
    hachiman "...Phew."

    hachiman "(The stage event is finally over. The workshop was a success too... Now we should have left enough of a mark to have the school recognize the Service Club's existence.)"

    hachiman "(We accomplished what we set out to do... Usually, this is where I'd feel relieved... but...)"

    scene bg event_stage day
    show yui school_uniform mid_center sad at kan_ch01_stand(960) zorder 3
    show flashback zorder 4
    with Fade(0.5, 1.9, 0.5, color="#fff")
    show head yui school_uniform face_center sad
    voice "audio/voice/02/YUI/12/YUI/yui000.ogg"
    yui "Today, when the event's over, I'll try talking to Yukinon."

    hide head
    voice "audio/voice/02/YUI/12/HA/ha001.ogg"
    hachiman "To Yukinoshita?"

    show yui school_uniform mid_center angry
    with dissolve
    show head yui school_uniform face_center angry
    voice "audio/voice/02/YUI/12/YUI/yui001.ogg"
    yui "Yeah. I have a lot I want to talk to her about."

    scene bg event_stage evening
    with Fade(0.5, 1.4, 0.5, color="#fff")
    hide head
    hachiman "(A lot, huh...)"

    stop music fadeout 0.4
    show head yui school_uniform face_left vhappy
    voice "audio/voice/02/YUI/12/YUI/yui002.ogg"
    yui "Hikki!"

    hide head
    voice "audio/voice/02/YUI/12/HA/ha003.ogg"
    hachiman "Huh?"

    play sound "audio/sfx/steps/se00_05_running_toward_2.ogg"
    show yui school_uniform mid_left annoyed at kan_ch01_stand(960) zorder 3
    with dissolve
    show head yui school_uniform face_left annoyed
    voice "audio/voice/02/YUI/12/YUI/yui003.ogg"
    yui "I finally found you! Why did you erase your presence and go somewhere like this!?"

    hide head
    voice "audio/voice/02/YUI/12/HA/ha004.ogg"
    hachiman "I mean, I have no recollection of erasing my presence, though. Does my invisibility turn on if I stay in one place too long...?"

    voice "audio/voice/02/YUI/12/HA/ha005.ogg"
    hachiman "Wait, what are you holding?"

    play music "audio/bgm/bgm62_savoring_this_joy_loop.ogg"
    scene ev yui_chocolate_gift a
    with dissolve
    voice "audio/voice/02/YUI/12/YUI/yui004.ogg"
    yui "Chocolate! I made it! With Yukinon!"

    voice "audio/voice/02/YUI/12/HA/ha006.ogg"
    hachiman "With Yukinoshita?"

    voice "audio/voice/02/YUI/12/YUI/yui005.ogg"
    yui "Yeah, so eat it! I put all of my feelings in it!"

    "I unravel the wrap she thrust at me. What was waiting for me inside was an incredibly weirdly shaped... chocolate?"

    "I mean, if she says it's chocolate, out of bare minimum politeness, I'll assume it is. It was a mysteriously shaped something that you could argue was chocolate."

    "If a museum presented this as an exhibition of mystery ore than flew in from space, I'd believe them, but if she says it's chocolate, I'll work on that assumption."

    voice "audio/voice/02/YUI/12/YUI/yui006.ogg"
    yui "Nuts, caramel and dry fruits. I put everything I like in it. With Yukinon."

    voice "audio/voice/02/YUI/12/HA/ha007.ogg"
    hachiman "...I see."

    "A completely self-indulgent chocolate she made with Yukinoshita."

    "Then I suppose they did in fact talk about a lot. Just the two of them."

    voice "audio/voice/02/YUI/12/HA/ha008.ogg"
    hachiman "I'll take it then, thank you."

    scene ev yui_chocolate_gift b
    with dissolve
    voice "audio/voice/02/YUI/12/YUI/yui007.ogg"
    yui "Yeah!"

    voice "audio/voice/02/YUI/12/HA/ha009.ogg"
    hachiman "「…………」"

    "It was sweet. After that, it was all kinds of things."

    "The hard nuts, the scent of caramel, oranges, strawberries, pineapple, and other fruits... I wasn't sure what I was tasting at this point."

    "The shape and the taste are weird, but even then--"

    scene ev yui_chocolate_gift c
    with dissolve
    voice "audio/voice/02/YUI/12/YUI/yui008.ogg"
    yui "H-How is it? Is it good?"

    voice "audio/voice/02/YUI/12/HA/ha010.ogg"
    hachiman "...I love it."

    voice "audio/voice/02/YUI/12/YUI/yui009.ogg"
    yui "R-Really?"

    voice "audio/voice/02/YUI/12/HA/ha011.ogg"
    hachiman "Yeah, this is my favorite. I like it better than anything else."

    voice "audio/voice/02/YUI/12/YUI/yui010.ogg"
    yui "「…………」"

    "Instead of nodding to myself, I ate the whole chocolate I was given in one go."

    "I chew, and chew, and chew."

    "While chewing, I thought of the words I would say."

    "The words that came to mind were sweeter than the chocolate and so embarrassing, I could die in the midst of saying them--"

    voice "audio/voice/02/YUI/12/HA/ha012.ogg"
    hachiman "...Yuigahama."

    voice "audio/voice/02/YUI/12/YUI/yui011.ogg"
    yui "Eh? Uh, yes!"

    "So I'll at least try to use a low voice, so as not to be heard by anyone else."

    "A quiet voice, as to not be found out by anyone in the world."

    "But still a voice that would definitely reach Yuigahama."

    voice "audio/voice/02/YUI/12/HA/ha013.ogg"
    hachiman "Yuigahama, I love..."

    scene ev yui_chocolate_gift d
    with dissolve
    voice "audio/voice/02/YUI/12/YUI/yui012.ogg"
    yui "......!"

    scene bg sky evening
    with dissolve
    "Nobody else knows of this."

    "In this world, only her and I know. Created after much trial and error--"

    "A secret poetry of love."

    scene black
    with dissolve
    pause 1.5
    return
