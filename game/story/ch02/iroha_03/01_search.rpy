label ch02_iroha_03_search:
    window auto hide
    play music "audio/bgm/bgm47_bonds_snap_without_warning_loop.ogg"
    scene bg shoe_lockers evening
    with dissolve
    hachiman "(Where did you go, Isshiki...)"

    show tobe school_uniform mid_center happy at kan_ch01_stand(960) zorder 3
    with dissolve
    show head tobe school_uniform face_center happy
    voice "audio/voice/02/IR/03/TO/to000.ogg"
    tobe "Oh, Hikitani-kun. What's wrong? You look outta whack."

    hide head
    voice "audio/voice/02/IR/03/HA/ha000.ogg"
    hachiman "Tobe, have you seen Isshiki?"

    show tobe school_uniform mid_center surprised
    with dissolve
    show head tobe school_uniform face_center surprised
    voice "audio/voice/02/IR/03/TO/to001.ogg"
    tobe "Irohasu? I have."

    hide head
    hachiman "(Seriously? He actually had an answer even though I just asked him because I have nothing to lose.)"

    voice "audio/voice/02/IR/03/HA/ha001.ogg"
    hachiman "And what happened?"

    show tobe school_uniform mid_center sad
    with dissolve
    show head tobe school_uniform face_center sad
    voice "audio/voice/02/IR/03/TO/to002.ogg"
    tobe "About that, she looked weird so I called out to her, but she completely ignored me."

    hide head
    voice "audio/voice/02/IR/03/HA/ha002.ogg"
    hachiman "That was the wrong question. Where did Isshiki go?"

    show head tobe school_uniform face_center sad
    voice "audio/voice/02/IR/03/TO/to003.ogg"
    tobe "Uh, towards the special purpose wing."

    hide head
    voice "audio/voice/02/IR/03/HA/ha003.ogg"
    hachiman "Thanks!"

    play sound "audio/sfx/steps/se00_00_running_away_1.ogg"
    scene black
    with dissolve
    show head tobe school_uniform face_center surprised
    voice "audio/voice/02/IR/03/TO/to004.ogg"
    tobe "Ah, wait, Hikitani-kun!?"

    stop sound fadeout 0.5
    pause 0.7
    scene bg school_hallway evening
    with dissolve
    hide head
    "I went to the special purpose wing, but Isshiki was nowhere to be found."

    hachiman "(If she's not in the Student Council room, where would she be? Can't be in the Service Club room since Yukinoshita has the key, so... hm?)"

    play sound "audio/sfx/random/se10_329_hallway_footsteps.ogg"
    hachiman "(Are those Isshiki's footsteps? They probably are. I feel like they are...)"

    "I felt strangely confident. I wonder if it's because we've been spending the past few days together."

    hachiman "(If there's one place that's deserted and a floor above, it's...)"

    stop music fadeout 0.4
    stop sound
    scene white
    with dissolve
    voice "audio/voice/02/IR/03/HA/ha004.ogg"
    hachiman "Isshiki."

    return
