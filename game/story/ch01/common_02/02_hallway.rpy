label ch01_common_02_hallway:
    stop music fadeout 0.4
    play sound "audio/sfx/steps/se00_04_running_toward_1.ogg"
    play music "audio/bgm/bgm57_iroha_incalculably_cute_loop.ogg"
    stop sound
    scene bg school_hallway day
    show iroha school_uniform mid_left vhappy at kan_ch01_stand(960) zorder 0
    with dissolve
    show head iroha school_uniform face_left vhappy
    voice "audio/voice/01/CMM/02/IR/ir000.ogg"
    iroha "Ah, senpai! I'm glad you're still here."

    hide head
    voice "audio/voice/01/CMM/02/HA/ha006.ogg"
    hachiman "Sure, what's up?"

    show iroha school_uniform mid_left happy
    with dissolve
    show head iroha school_uniform face_left happy
    voice "audio/voice/01/CMM/02/IR/ir001.ogg"
    iroha "I just remembered we haven't actually decided where we're gonna meet up today."

    voice "audio/voice/01/CMM/02/IR/ir002.ogg"
    iroha "Are you okay with meeting up at the school gate?"

    hide head
    voice "audio/voice/01/CMM/02/HA/ha007.ogg"
    hachiman "We can just meet up at the community center. We both know where it is and it's close. Besides, if we go together, your friends might start whispering about us and that'd be embarrassing..."

    show iroha school_uniform mid_center pout
    with dissolve
    show head iroha school_uniform face_center pout
    voice "audio/voice/01/CMM/02/IR/ir003.ogg"
    iroha "Excuse me?"

    hide head
    hachiman "(Damn, Irohasu has the straightest face I've ever seen on her. I thought she'd just hit me with the \"You don't have friend anyway, senpai.\", but she looks dead serious. Maybe it's a generational gap. What's wrong with my generation...)"

    show iroha school_uniform mid_center annoyed
    with dissolve
    show head iroha school_uniform face_center annoyed
    voice "audio/voice/01/CMM/02/IR/ir004.ogg"
    iroha "Right, well it doesn't matter to me either way... Say, you're worried about rumors, senpai?"

    hide head
    voice "audio/voice/01/CMM/02/HA/ha008.ogg"
    hachiman "No, I just think it'd be a bit, you know... if it backfires on you. I personally absolutely and completely don't care."

    show iroha school_uniform mid_center happy
    with dissolve
    show head iroha school_uniform face_center happy
    voice "audio/voice/01/CMM/02/IR/ir005.ogg"
    iroha "Ah. That's right, your mental game is insane for no reason, senpai. You wouldn't mind rumors..."

    show iroha school_uniform mid_center annoyed
    with dissolve
    show head iroha school_uniform face_center annoyed
    voice "audio/voice/01/CMM/02/IR/ir006.ogg"
    iroha "Ah! Were you trying to hit on me just now!? Was that the \"I don't mind rumors = I don't mind rumors of us dating = I don't mind dating you\"!?"

    show iroha school_uniform mid_right happy
    with dissolve
    show head iroha school_uniform face_right happy
    voice "audio/voice/01/CMM/02/IR/ir007.ogg"
    iroha "I don't mind guys taking the \"I don't want to burden you\" approach, but I personally want to be properly confessed to, sorry!"

    hide head
    voice "audio/voice/01/CMM/02/HA/ha009.ogg"
    hachiman "Yeah, sure. Uh-huh. Gotcha."

    show iroha school_uniform mid_right annoyed
    with dissolve
    show head iroha school_uniform face_right annoyed
    voice "audio/voice/01/CMM/02/IR/ir008.ogg"
    iroha "Aren't you being kind of lazy with your replies recently, senpai?"

    hide head
    voice "audio/voice/01/CMM/02/HA/ha010.ogg"
    hachiman "Just your imagination. Anyhow, we're meeting up at the community center."

    show iroha school_uniform mid_center happy
    with dissolve
    show head iroha school_uniform face_center happy
    voice "audio/voice/01/CMM/02/IR/ir009.ogg"
    iroha "Okay. Until later then. Good to work with you~"

    play sound "audio/sfx/steps/se00_00_running_away_1.ogg"
    hide iroha
    with dissolve
    hide head
    hachiman "(There's still a bit before the conference. I guess I'll go and kill some time.)" (interact=False)

    $ renpy.display_menu([
        ("In the hallway||廊下", None),
        ("At the entrance||昇降口", None),
        ("At the station||駅前", True),
    ], screen="kan_cards", _kwargs={"replay": True})

    stop sound
    stop music fadeout 0.4
    hachiman "(...1 guess I'll go wander around the station.)"

    return
