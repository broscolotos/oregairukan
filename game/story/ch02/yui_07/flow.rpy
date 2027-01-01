label ch02_yui_07:
    window auto hide
    play sound "audio/sfx/vehicle/se06_315_heavy_breathing.ogg"
    scene bg train day with Fade(0.5, 2.0, 0.5)
    pause 2.1
    stop sound fadeout 0.5
    play ambient "audio/sfx/steps/se00_17l_running_long_2_loop.ogg" loop
    scene bg city_street day
    with Fade(0.5, 1.2, 0.5)
    voice "audio/voice/02/YUI/07/HA/ha000.ogg"
    hachiman "Hah, hah, hah......!"

    stop ambient fadeout 0.5
    play music "audio/bgm/bgm29_service_club_awaits_requests_loop.ogg"
    scene bg shopping_arcade day
    with Fade(0.5, 0.9, 0.5)
    voice "audio/voice/02/YUI/07/HA/ha001.ogg"
    hachiman "Hah... I-I made it in time somehow..."

    "Completely out of breath and heaving, I leaned against the wall."

    "I ran full speed from my detour and my heart was beating so fast, it was almost painful. But that wasn't just because I ran."

    "The time is ten past two."

    "There's still ten minutes until me and Yuigahama are supposed to meet."

    "It took me longer to get here than I thought. The train used the delay trap card, so I thought I won't make it in time."

    "As I get my breathing in order, I look over my surroundings."

    "I blankly stare at people walking about. Couple, couple, married couple, a group of middle schoolers, parents with kids, another couple..."

    "Suddenly, I remember the conversation I had with Yuigahama on the phone yesterday."

    scene bg hachiman_room night at kan_cam(1.5, 13.33, 113.3)
    show flashback zorder 4
    with Fade(0.5, 0.9, 0.5, color="#fff")
    show head yui party face_center surprised
    voice "audio/voice/02/YUI/07/YUI/yui000.ogg"
    yui "...Tomorrow?"

    hide head
    voice "audio/voice/02/YUI/07/HA/ha002.ogg"
    hachiman "Yeah, but only if you can. I'll appreciate it if you make time."

    show head yui party face_left pout
    voice "audio/voice/02/YUI/07/YUI/yui001.ogg"
    yui "I can, sure... But why?"

    hide head
    voice "audio/voice/02/YUI/07/HA/ha003.ogg"
    hachiman "Well, you know, I have to do some shopping for the event, so I wanted you to come with me."

    scene bg shopping_arcade day
    with Fade(0.5, 0.8, 0.5, color="#fff")
    "--I lied. I mean, after we agreed to meet up, I checked if we needed anything for tomorrow after the fact and came up with a few things we might need, so it's not a complete lie."

    "But why am I doing such underhanded things you may ask? It's because I realized something."

    "Now that I think about it, maybe I didn't need to come up with schemes like this."

    "Maybe I didn't need to race against the clock, worry, hesitate, run and corner myself, but..."

    "If I can just get a little bit of time to talk to her, it'll be worth it."

    hachiman "(But even if I can't, I...)"

    "As if to warm my completely cold hand, as if to wipe the sweat off it, I put it in my pocket and double check."

    "The feel. The emotion. The sentiment."

    "And as I started relaxing my breathing--"

    show head yui coat face_left happy
    voice "audio/voice/02/YUI/07/YUI/yui002.ogg"
    yui "Hikki."

    hide head
    voice "audio/voice/02/YUI/07/HA/ha005.ogg"
    hachiman "Huh?"

    play music "audio/bgm/bgm56_yui_reads_the_room_loop.ogg"
    scene bg shopping_arcade day at kan_cam(1.5, 640, 126.7)
    show yui coat mid_right vhappy at kan_ch01_stand(960) zorder 3
    with dissolve
    show head yui coat face_right vhappy
    voice "audio/voice/02/YUI/07/YUI/yui003.ogg"
    yui "Yahallo!"

    hide head
    voice "audio/voice/02/YUI/07/HA/ha006.ogg"
    hachiman "Uh, hi..."

    hachiman "(That scared me... I thought someone I didn't know called out to me... What am I thinking? It's not like strangers would have a reason to talk to me...)"

    show yui coat mid_center pout
    with dissolve
    show head yui coat face_center pout
    voice "audio/voice/02/YUI/07/YUI/yui004.ogg"
    yui "Sorry, did I make you wait?"

    hide head
    voice "audio/voice/02/YUI/07/HA/ha007.ogg"
    hachiman "No, not at all... I just got here."

    show yui coat mid_center happy
    with dissolve
    show head yui coat face_center happy
    $ kan_face_at(3.7, "yui surprised")
    voice "audio/voice/02/YUI/07/YUI/yui005.ogg"
    yui "You did? That's good then... Wait, where's Yukinon?"

    hide head
    voice "audio/voice/02/YUI/07/HA/ha008.ogg"
    hachiman "Oh, Yukinoshita won't be coming today."

    show yui coat mid_left surprised
    with dissolve
    show head yui coat face_left surprised
    voice "audio/voice/02/YUI/07/YUI/yui006.ogg"
    yui "Eh, she isn't? You said we were buying stuff for tomorrow, so I thought for sure we'd all go."

    hide head
    voice "audio/voice/02/YUI/07/HA/ha009.ogg"
    hachiman "Well, you know..."

    hachiman "(That's just an excuse I came up with, so...)"

    hachiman "(It can't be helped. Actually, it can be helped. I kind of feel like a terrible man that lies to women to lure them out...)"

    voice "audio/voice/02/YUI/07/HA/ha011.ogg"
    hachiman "A-Anyway, want to get going?"

    show yui coat mid_left pout
    with dissolve
    show head yui coat face_left pout
    voice "audio/voice/02/YUI/07/YUI/yui007.ogg"
    yui "Eh? Oh, sure. Say, you said we were going to be buying stuff for the event tomorrow, but what are we actually buying?"

    hide head
    voice "audio/voice/02/YUI/07/HA/ha012.ogg"
    hachiman "Oh, right. There's a lot of things..."

    show head yui coat face_left pout
    voice "audio/voice/02/YUI/07/YUI/yui008.ogg"
    yui "...Is it gonna be like, a lot to carry?"

    hide head
    voice "audio/voice/02/YUI/07/HA/ha013.ogg"
    hachiman "No, not really. It's just, you know, a few little things. If we forget these, we'd have to buy them tomorrow and it would make our lives suck."

    show yui coat mid_center happy
    with dissolve
    show head yui coat face_center happy
    voice "audio/voice/02/YUI/07/YUI/yui009.ogg"
    yui "Oh~ Good thing we came then! Let's go buy everything right now."

    hide head
    voice "audio/voice/02/YUI/07/HA/ha014.ogg"
    hachiman "Hm? Yeah, that's fine, but I thought we should take a little detour."

    show head yui coat face_center happy
    voice "audio/voice/02/YUI/07/YUI/yui010.ogg"
    yui "A detour? I don't mind, but... are you sure you don't want to do the shopping first?"

    hide head
    voice "audio/voice/02/YUI/07/HA/ha015.ogg"
    hachiman "Yeah, I have a list, so I won't forget anything if we do it later."

    show yui coat mid_center pout
    with dissolve
    show head yui coat face_center pout
    voice "audio/voice/02/YUI/07/YUI/yui011.ogg"
    yui "I... trust you, but..."

    hide head
    voice "audio/voice/02/YUI/07/HA/ha016.ogg"
    hachiman "Well, we've more or less finished preparing for tomorrow, so let's take it easy."

    show yui coat mid_center happy
    with dissolve
    show head yui coat face_center happy
    voice "audio/voice/02/YUI/07/YUI/yui012.ogg"
    yui "...Alright. Then just for a little while, we'll go on a detour."

    hide head
    voice "audio/voice/02/YUI/07/HA/ha017.ogg"
    hachiman "Yeah, let's go."

    show head yui coat face_center happy
    voice "audio/voice/02/YUI/07/YUI/yui013.ogg"
    yui "O-Okay."

    hide head
    play ambient "audio/sfx/steps/se00_21l_group_walking_long_2_ringing_loop.ogg" loop
    scene black
    with dissolve
    pause 4.0
    stop ambient fadeout 1.0
    return
