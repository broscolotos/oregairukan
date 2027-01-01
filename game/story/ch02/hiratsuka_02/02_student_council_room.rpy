label ch02_hiratsuka_02_student_council_room:
    window auto hide Dissolve(1)
    stop music fadeout 1
    scene bg student_council_room day
    with Fade(1, 1.5, 1)
    play music "audio/bgm/bgm61_whoever_has_fun_wins_loop.ogg"
    pause 0.3
    window auto show Dissolve(0.4)
    voice "audio/voice/02/SIZ/02/HA/ha019.ogg"
    hachiman "Are you in here, Isshiki?"

    window auto hide Dissolve(0.4)
    pause 0.8
    scene bg student_council_room day
    show iroha school_uniform mid_center happy at kan_ch01_stand(960) zorder 3
    with Dissolve(0.3)
    show head iroha school_uniform face_center happy
    window auto show Dissolve(0.4)
    voice "audio/voice/02/SIZ/02/IR/ir000.ogg"
    iroha "Ah, senpai. Good timing. I just finished the script you asked me to write and I wanted you to check it."

    hide head
    voice "audio/voice/02/SIZ/02/HA/ha020.ogg"
    hachiman "Eh? Already? Wasn't that too fast?"

    show iroha school_uniform mid_center vhappy
    with dissolve
    show head iroha school_uniform face_center vhappy
    voice "audio/voice/02/SIZ/02/IR/ir001.ogg"
    iroha "I'm the type of girl that can do things if she puts her mind to it."

    hide head
    voice "audio/voice/02/SIZ/02/HA/ha021.ogg"
    hachiman "That's basically like saying you'll never do things you don't want to do."

    show iroha school_uniform mid_center annoyed
    with dissolve
    show head iroha school_uniform face_center annoyed
    voice "audio/voice/02/SIZ/02/IR/ir002.ogg"
    iroha "Excuse me? Who would? If it raises my reputation and makes my life easier after then that's a different story, but I don't get why I would take the initiative in doing something I don't want to do."

    hide head
    hachiman "(She really thinks like I do... I can relate. But then again, there's work that has to be done.)"

    voice "audio/voice/02/SIZ/02/HA/ha022.ogg"
    hachiman "Anyway, I got it. I'll look over it so hand it over."

    show iroha school_uniform mid_left happy
    with dissolve
    show head iroha school_uniform face_left happy
    voice "audio/voice/02/SIZ/02/IR/ir003.ogg"
    iroha "Okay!"

    window auto hide Dissolve(0.4)
    pause 0.7
    scene bg student_council_room day at kan_cam(1.5, 586.7, 140)
    with Dissolve(0.3)
    hide head
    pause 0.35
    window auto show Dissolve(0.4)
    hachiman "(Mhm... Looks like Isshiki's adapted to the student council, because out of all the materials I've looked over, hers is easiest to digest.)"

    hachiman "(All the companies get to have a presentation that's about equal in content and length. Not bad. But...)"

    hachiman "(The latter part continues on with the same type of presentation, so people might start to find it boring and it might push them away.)"

    hachiman "(Or maybe I'm just overthinking. In any case, I guess I'll touch it up a little...)"

    window auto hide Dissolve(0.4)
    pause 1.4
    scene bg student_council_room day
    show iroha school_uniform mid_right surprised at kan_ch01_stand(960) zorder 3
    with Dissolve(0.3)
    show head iroha school_uniform face_right surprised
    window auto show Dissolve(0.4)
    voice "audio/voice/02/SIZ/02/IR/ir004.ogg"
    iroha "Huh? Did I get something wrong?"

    hide head
    voice "audio/voice/02/SIZ/02/HA/ha023.ogg"
    hachiman "Hm? No, I think it's basically perfect."

    show iroha school_uniform mid_right sad
    with dissolve
    show head iroha school_uniform face_right sad
    voice "audio/voice/02/SIZ/02/IR/ir005.ogg"
    iroha "Wow, what's with that? \"Basically\" perfect. I'm the type of girl that isn't pleased by good words with extra attachments."

    hide head
    voice "audio/voice/02/SIZ/02/HA/ha024.ogg"
    hachiman "I mean, there's just a few places that need touching up. Sorry, but can you send me the data?"

    show iroha school_uniform mid_right happy
    with dissolve
    show head iroha school_uniform face_right happy
    voice "audio/voice/02/SIZ/02/IR/ir006.ogg"
    iroha "Right, well, that's fine, I guess... Say, won't it be faster if I handle the corrections?"

    hide head
    voice "audio/voice/02/SIZ/02/HA/ha025.ogg"
    hachiman "I've been having you in constant attendance recently and I bet you have a mountain of student council stuff you need to take care of. I'll handle the script."

    show iroha school_uniform mid_center happy
    with dissolve
    show head iroha school_uniform face_center happy
    voice "audio/voice/02/SIZ/02/IR/ir007.ogg"
    iroha "I understand. Then I'll take you up on that."

    voice "audio/voice/02/SIZ/02/IR/ir008.ogg"
    iroha "But don't overdo it, senpai. If you feel like it's getting tough, please talk to me."

    hide head
    voice "audio/voice/02/SIZ/02/HA/ha026.ogg"
    hachiman "Yeah, I got it."

    show iroha school_uniform mid_left sad
    with dissolve
    show head iroha school_uniform face_left sad
    $ kan_face_at(2.2, "iroha happy")
    voice "audio/voice/02/SIZ/02/IR/ir009.ogg"
    show iroha speaking
    iroha "Are you sure? I'm sending the data over then."
    show iroha -speaking

    hide head
    voice "audio/voice/02/SIZ/02/HA/ha027.ogg"
    hachiman "Alright."

    return
