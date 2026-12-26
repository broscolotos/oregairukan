label ch02_hiratsuka_03_clubroom:
    window auto hide
    play music "audio/bgm/bgm63_the_distance_quietly_grows_loop.ogg"
    play sound "audio/sfx/interactions/se01_304_keyboard_typing.ogg"
    scene bg clubroom day
    with dissolve
    "It's been a few days. Yukinoshita and Yuigahama left before me and I'm here by myself, solemnly working away."

    "I haven't even finished half of the tasks that've piled up. I've ordered the important things to deal with by priority and I'm going about them."

    "Because I'm the bottleneck, other tasks are getting delayed as well."

    "I know I can leave this kind of work to other people that can manage it, but I'm preoccupied with getting the small details right, so rather than leaving it up to other people, I'm doing it myself."

    "As a result, the tasks at hand are centered around me and delays are a fact. I know it'll be more efficient to not pay much attention to the small details and just get it done, but--"

    stop sound
    hide head
    window auto hide Dissolve(0.5)
    scene white
    with Dissolve(0.3)
    pause 1.3
    scene ev hiratsuka_bar c
    show flashback zorder 4
    with Dissolve(0.5)
    pause 0.6
    scene white
    with Dissolve(0.3)
    pause 1.1
    scene bg clubroom day
    with Dissolve(0.5)
    hachiman "(...Well, just thinking about it gets me nowhere. This one time, I can't fail.)"

    stop music fadeout 0.4
    window auto hide Dissolve(0.2)
    scene black
    with Dissolve(0.5)
    scene bg clubroom day
    with Dissolve(0.3)
    voice "audio/voice/02/SIZ/03/HA/ha000.ogg"
    hachiman "Right..."

    hachiman "(I feel kind of dizzy... I've been working non-stop since earlier and I haven't slept much. Maybe it's coming back to bite me?)"

    hachiman "(Should I take a nap? I think I'll be most efficient that way... But there's still a mountain of things I have to get done...)"

    voice "audio/voice/02/SIZ/03/HA/ha001.ogg"
    hachiman "「…………」"

    voice "audio/voice/02/SIZ/03/HA/ha002.ogg"
    hachiman "「……zzz」"

    hide head
    window auto hide Dissolve(0.5)
    scene black
    with Dissolve(0.5)
    pause 1.1
    scene bg clubroom evening
    with Dissolve(0.5)
    voice "audio/voice/02/SIZ/03/HA/ha003.ogg"
    hachiman "Damn, I fell asleep... What time is it?"

    show head hiratsuka school_uniform face_center annoyed
    voice "audio/voice/02/SIZ/03/SIZ/siz000.ogg"
    hiratsuka "Hikigaya."

    hide head
    voice "audio/voice/02/SIZ/03/HA/ha004.ogg"
    hachiman "Woah!? You scared me..."

    hide head
    window auto hide Dissolve(0.5)
    pause 0.8
    play music "audio/bgm/bgm60_hiratsuka_wreathed_in_smoke_loop.ogg"
    show hiratsuka school_uniform mid_left happy at kan_ch01_stand(960) zorder 3
    with Dissolve(0.5)
    show head hiratsuka school_uniform face_left happy
    voice "audio/voice/02/SIZ/03/SIZ/siz001.ogg"
    hiratsuka "Sorry. You were out like a light. I felt bad about waking you, so I waited it out."

    hide head
    voice "audio/voice/02/SIZ/03/HA/ha005.ogg"
    hachiman "Ah, my bad."

    show head hiratsuka school_uniform face_left happy
    voice "audio/voice/02/SIZ/03/SIZ/siz002.ogg"
    hiratsuka "Come on, I know you've been busy since we decided we're doing a PR event. Don't worry about it."

    hide head
    hachiman "(Wait, was sensei here ever since I fell asleep? Could she have seen my sleeping face? Woah, that's so embarrassing! What am I, some pure maiden?)"

    voice "audio/voice/02/SIZ/03/HA/ha006.ogg"
    hachiman "Did you need me for something?"

    show hiratsuka school_uniform mid_center happy
    with dissolve
    show head hiratsuka school_uniform face_center happy
    voice "audio/voice/02/SIZ/03/SIZ/siz003.ogg"
    hiratsuka "Not for anything per say. I saw Yukinoshita and Yuigahama some time ago and they told me you've been working overtime here recently."

    voice "audio/voice/02/SIZ/03/SIZ/siz004.ogg"
    hiratsuka "I had things like staff meetings and preparations for classes to do and I couldn't really show my face here, so I came to check on how things were going."

    hide head
    voice "audio/voice/02/SIZ/03/HA/ha007.ogg"
    hachiman "Oh, I see..."

    show hiratsuka school_uniform mid_center annoyed
    with dissolve
    show head hiratsuka school_uniform face_center annoyed
    voice "audio/voice/02/SIZ/03/SIZ/siz005.ogg"
    hiratsuka "With that said, it's about time to go home. Put your work off for tomorrow and get ready to go."

    hide head
    voice "audio/voice/02/SIZ/03/HA/ha008.ogg"
    hachiman "Got it."

    hachiman "(It's already this late? I didn't get to finish all the things I had to for today at all... Looks like another all-nighter is in order...)"

    voice "audio/voice/02/SIZ/03/HA/ha009.ogg"
    hachiman "I'm going on home then."

    show hiratsuka school_uniform mid_left happy
    with dissolve
    show head hiratsuka school_uniform face_left happy
    voice "audio/voice/02/SIZ/03/SIZ/siz006.ogg"
    hiratsuka "Since we're together anyway, I'll escort you home. Today's a no overtime day for me. I'll bring the car around, so wait at the front gate."

    hide head
    voice "audio/voice/02/SIZ/03/HA/ha010.ogg"
    hachiman "No, it's fine. I have a bike. I can go home by myself."

    show hiratsuka school_uniform mid_left frown
    with dissolve
    show head hiratsuka school_uniform face_left frown
    voice "audio/voice/02/SIZ/03/SIZ/siz007.ogg"
    hiratsuka "That won't work. If I let you go home alone in the state you are today, I'd feel bad if you got into an accident."

    show hiratsuka school_uniform mid_left happy
    with dissolve
    show head hiratsuka school_uniform face_left happy
    voice "audio/voice/02/SIZ/03/SIZ/siz008.ogg"
    hiratsuka "Well, it might just be needless anxiety on my part, but do listen to me at least for today."

    hide head
    voice "audio/voice/02/SIZ/03/HA/ha011.ogg"
    hachiman "Right... If you're so inclined..."

    return
