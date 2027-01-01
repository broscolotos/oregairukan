label ch02_yui_04_park:
    play sound "audio/sfx/interactions/se01_77_clothes_rustle.ogg"
    scene bg park evening
    with Fade(0.5, 1.6, 0.5)
    hide head
    play sound "audio/sfx/steps/se00_07_walking_toward_2_ringing.ogg"
    pause 1.5
    stop sound fadeout 0.5
    voice "audio/voice/02/YUI/04/HA/ha006.ogg"
    hachiman "Here you go. You're okay with milk tea, right?"

    show yui school_uniform mid_left happy at kan_ch01_stand(960) zorder 3
    with dissolve
    show head yui school_uniform face_left happy
    voice "audio/voice/02/YUI/04/YUI/yui007.ogg"
    yui "Thanks. Oh, the money..."

    hide head
    voice "audio/voice/02/YUI/04/HA/ha007.ogg"
    hachiman "I mean, it's just 130 yen, so don't sweat it."

    show yui school_uniform mid_center happy
    with dissolve
    show head yui school_uniform face_center happy
    voice "audio/voice/02/YUI/04/YUI/yui008.ogg"
    yui "I see... Alright. Then I'll take you up on that."

    stop music fadeout 0.4
    hide head
    voice "audio/voice/02/YUI/04/HA/ha008.ogg"
    hachiman "Sure."

    play sound "audio/sfx/interactions/se01_76_water_ripple.ogg"
    scene bg sky evening
    with dissolve
    show head yui school_uniform face_left sad
    voice "audio/voice/02/YUI/04/YUI/yui009.ogg"
    yui "Hah..."

    stop sound
    hide head
    "She looked up, faraway look in her eyes. Seeing her from the side, something bothered me."

    "It's similar to what I felt when we went to Disney Sea just a few days ago."

    "Ever since that day, Yuigahama sometimes makes this face."

    "I might just be imagining things. You can't understand peoples' feelings from the outside. You can't tell what's happening on the other side of a door if you don't open it."

    "So I knocked on the door. Carefully..."

    play music "audio/bgm/bgm62_savoring_this_joy_loop.ogg"
    scene bg park evening
    show yui school_uniform mid_left sad at kan_ch01_stand(960) zorder 3
    with dissolve
    voice "audio/voice/02/YUI/04/HA/ha009.ogg"
    hachiman "...So? What's wrong? Are you worried about something?"

    show yui school_uniform mid_left surprised
    with dissolve
    show head yui school_uniform face_left surprised
    voice "audio/voice/02/YUI/04/YUI/yui010.ogg"
    yui "Eh?"

    hide head
    voice "audio/voice/02/YUI/04/HA/ha010.ogg"
    hachiman "I mean, it'd be nice if I'm just imagining things, but recently, you've been looking really down. I can't really tell if something's actually up."

    show yui school_uniform mid_left sad
    with dissolve
    show head yui school_uniform face_left sad
    voice "audio/voice/02/YUI/04/YUI/yui011.ogg"
    yui "...You really take note of people, Hikki."

    hide head
    voice "audio/voice/02/YUI/04/HA/ha011.ogg"
    hachiman "You think?"

    show head yui school_uniform face_left sad
    voice "audio/voice/02/YUI/04/YUI/yui012.ogg"
    yui "Yeah. You're taking note of me right now."

    hide head
    voice "audio/voice/02/YUI/04/HA/ha012.ogg"
    hachiman "Well, I'm a master loner. They used to write \"Hobby: Observing people\" in my report cards. That's how much I watch other people."

    show yui school_uniform mid_center happy
    with dissolve
    show head yui school_uniform face_center happy
    voice "audio/voice/02/YUI/04/YUI/yui013.ogg"
    yui "Oh, cool. That's honestly really creepy."

    hide head
    voice "audio/voice/02/YUI/04/HA/ha013.ogg"
    hachiman "Ouch..."

    show yui school_uniform mid_center vhappy
    with dissolve
    show head yui school_uniform face_center vhappy
    $ kan_face_at(2.7, "yui happy")
    voice "audio/voice/02/YUI/04/YUI/yui014.ogg"
    yui "Fufu... Hey, Hikki?"

    hide head
    voice "audio/voice/02/YUI/04/HA/ha014.ogg"
    hachiman "What?"

    show yui school_uniform mid_right happy
    with dissolve
    show head yui school_uniform face_right happy
    voice "audio/voice/02/YUI/04/YUI/yui015.ogg"
    yui "You said it before, right? You know... If you want this and that and put everything you crave in, the chocolate won't be good."

    hide head
    voice "audio/voice/02/YUI/04/HA/ha015.ogg"
    hachiman "Yeah, I did say that."

    show yui school_uniform mid_right angry
    with dissolve
    show head yui school_uniform face_right angry
    voice "audio/voice/02/YUI/04/YUI/yui016.ogg"
    yui "I think that's really true. Honestly."

    show yui school_uniform mid_right happy
    with dissolve
    show head yui school_uniform face_right happy
    voice "audio/voice/02/YUI/04/YUI/yui017.ogg"
    yui "Wanting everything is just being selfish. It would ruin the chocolate."

    hide head
    voice "audio/voice/02/YUI/04/HA/ha016.ogg"
    hachiman "「…………」"

    show yui school_uniform mid_center happy
    with dissolve
    show head yui school_uniform face_center happy
    voice "audio/voice/02/YUI/04/YUI/yui018.ogg"
    yui "So... I thought I'd draw a line."

    hide head
    voice "audio/voice/02/YUI/04/HA/ha017.ogg"
    hachiman "Draw a line?"

    show yui school_uniform mid_center angry
    with dissolve
    show head yui school_uniform face_center angry
    voice "audio/voice/02/YUI/04/YUI/yui019.ogg"
    yui "That's right, a line. For me, Yukinon and you, Hikki. A line that'll let everything be okay and let us get along as we always have."

    scene black
    with dissolve
    hide head
    "As she said this, Yuigahama lowered her head a bit and patted the can she had in her hand with her thumbs."

    "As I was wondering what she could possibly mean by drawing a line, she looked at me."

    scene bg park evening at kan_cam(1.5, 320, 126.7)
    show yui school_uniform near_center angry at kan_ch01_stand(960) zorder 3
    with Fade(0.0, 2.0, 0.5)
    show head yui school_uniform face_center angry
    voice "audio/voice/02/YUI/04/YUI/yui020.ogg"
    yui "I like you, Hikki."

    hide head
    voice "audio/voice/02/YUI/04/HA/ha018.ogg"
    hachiman "......!"

    show yui school_uniform near_center sad
    with dissolve
    show head yui school_uniform face_center sad
    voice "audio/voice/02/YUI/04/YUI/yui021.ogg"
    yui "But I like Yukinon just as much. I like the time all three of us spend at the Service Club too..."

    voice "audio/voice/02/YUI/04/YUI/yui022.ogg"
    yui "But if I picked just one thing, I'll lose everything I didn't pick."

    voice "audio/voice/02/YUI/04/YUI/yui023.ogg"
    yui "I really want all of it, but... it's impossible."

    hide head
    voice "audio/voice/02/YUI/04/HA/ha019.ogg"
    hachiman "「…………」"

    show yui school_uniform near_center happy
    with dissolve
    show head yui school_uniform face_center happy
    voice "audio/voice/02/YUI/04/YUI/yui024.ogg"
    yui "So I chose not to pick anything. If I do that, I'll at least be able to keep the relationships we have now..."

    hide head
    voice "audio/voice/02/YUI/04/HA/ha020.ogg"
    hachiman "Yuigahama..."

    show yui school_uniform near_center vhappy
    with dissolve
    show head yui school_uniform face_center vhappy
    voice "audio/voice/02/YUI/04/YUI/yui025.ogg"
    yui "Hehe, just kidding."

    hide head
    "She followed up a really unnatural attempt at glossing things over with an even more unnatural smile."

    "Looking at Yuigahama, who didn't seem sure whether to laugh or cry, I wanted to talk to her, but I didn't know how."

    scene bg park evening
    show yui school_uniform mid_left happy at kan_ch01_stand(960) zorder 3
    with dissolve
    show head yui school_uniform face_left happy
    voice "audio/voice/02/YUI/04/YUI/yui026.ogg"
    yui "Sorry I made you come with me all the way here, Hikki. Thank you for hearing me out. I feel a weight off my shoulders."

    hide head
    voice "audio/voice/02/YUI/04/HA/ha021.ogg"
    hachiman "...Sure."

    show yui school_uniform mid_center happy
    with dissolve
    show head yui school_uniform face_center happy
    voice "audio/voice/02/YUI/04/YUI/yui027.ogg"
    yui "I should start heading home... What will you do, Hikki?"

    hide head
    voice "audio/voice/02/YUI/04/HA/ha022.ogg"
    hachiman "...I'll stay and rest for a bit."

    show yui school_uniform mid_center happy
    with dissolve
    show head yui school_uniform face_center happy
    $ kan_face_at(4.1, "yui vhappy")
    voice "audio/voice/02/YUI/04/YUI/yui028.ogg"
    yui "Okay. Then... Bye-bye, Hikki. See you tomorrow."

    hide head
    voice "audio/voice/02/YUI/04/HA/ha023.ogg"
    hachiman "...Yeah."

    play sound "audio/sfx/steps/se00_03_walking_away_2.ogg"
    hide yui
    with dissolve
    "While waving her hand, Yuigahama headed for the park exit. So I waved back."

    "And I finally noticed. What I haven't noticed until now. What I was pretending not to notice."

    "What I was trying to protect."

    "If I continued being ignorant, I would be able to casually wave. Though now that I became aware, I franticly continued waving my hand until I could no longer see her."

    return
