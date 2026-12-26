define ch03_iroha_02_chat = (
    ("iroha", 37, 122, 474, 105, "Sorry for the wait♪"),
)


label ch03_iroha_02_school_entrance:
    window auto hide
    scene bg school_entrance evening
    with dissolve
    hachiman "(Man, Isshiki said she'll just get her bag, but she sure is taking her time...)"

    play sound "audio/sfx/tech/se03_00l_phone_vibrate_loop.ogg"
    voice "audio/voice/03/IR/02/HA/ha000.ogg"
    hachiman "Hm?"

    window hide
    call screen kan_chapter_chat(ch03_iroha_02_chat, 1)
    window auto

    play music "audio/bgm/bgm61_whoever_has_fun_wins_loop.ogg"
    show head iroha school_uniform face_center vhappy
    voice "audio/voice/03/IR/02/IR/ir000.ogg"
    iroha "Se~npai."

    show iroha school_uniform mid_center happy at kan_ch01_stand(960) zorder 3
    with dissolve
    hide head
    voice "audio/voice/03/IR/02/HA/ha001.ogg"
    hachiman "You took your time."

    show iroha school_uniform mid_center annoyed
    with dissolve
    show head iroha school_uniform face_center annoyed
    voice "audio/voice/03/IR/02/IR/ir001.ogg"
    iroha "Uh, is that all?"

    hide head
    voice "audio/voice/03/IR/02/HA/ha002.ogg"
    hachiman "I mean, you didn't have to go to the trouble of e-mailing me."

    show iroha school_uniform mid_left sad
    with dissolve
    show head iroha school_uniform face_left sad
    voice "audio/voice/03/IR/02/IR/ir002.ogg"
    iroha "Yikes, so cold. So dull. So boring. So dull."

    voice "audio/voice/03/IR/02/IR/ir003.ogg"
    iroha "By the way, you're really dry when it comes to texting, senpai. You don't text at all."

    hide head
    voice "audio/voice/03/IR/02/HA/ha003.ogg"
    hachiman "I wouldn't call myself dry, I just don't have anything to say, I guess..."

    show iroha school_uniform mid_left annoyed
    with dissolve
    show head iroha school_uniform face_left annoyed
    voice "audio/voice/03/IR/02/IR/ir004.ogg"
    iroha "There it is. The mindset that if you don't have anything to talk about, you shouldn't text. That's not how that works, you know?"

    hide head
    voice "audio/voice/03/IR/02/HA/ha004.ogg"
    hachiman "「…………」"

    show iroha school_uniform mid_center annoyed
    with dissolve
    show head iroha school_uniform face_center annoyed
    voice "audio/voice/03/IR/02/IR/ir005.ogg"
    iroha "You might've been doing fine doing it your own way when you were on your own, but you're not alone anymore. Match my energy a bit, please."

    hide head
    voice "audio/voice/03/IR/02/HA/ha005.ogg"
    hachiman "Well, I'll optimistically consider in that direction."

    show iroha school_uniform mid_center sad
    with dissolve
    show head iroha school_uniform face_center sad
    voice "audio/voice/03/IR/02/IR/ir006.ogg"
    iroha "That definitely sounds like you won't do anything..."

    show iroha school_uniform mid_right happy
    with dissolve
    show head iroha school_uniform face_right happy
    voice "audio/voice/03/IR/02/IR/ir007.ogg"
    iroha "I feel like you haven't changed at all, senpai. Since then."

    hide head
    voice "audio/voice/03/IR/02/HA/ha006.ogg"
    hachiman "You think?"

    show iroha school_uniform mid_right annoyed
    with dissolve
    show head iroha school_uniform face_right annoyed
    voice "audio/voice/03/IR/02/IR/ir008.ogg"
    iroha "I do~. You're not paying any more attention to me in the club room."

    voice "audio/voice/03/IR/02/IR/ir009.ogg"
    iroha "I went out of my way to come see you too. Couldn't you have done at least something?"

    hide head
    voice "audio/voice/03/IR/02/HA/ha007.ogg"
    hachiman "I mean, you've been coming and staying in the clubroom to do nothing in particular since way back. And please spare me on doing any kind of couple-related things in front of them..."

    hachiman "(This brings back partners-in-crime trauma... I wouldn't want to flirt in front of Komachi, too... I'll lose dignity as an older brother. Oh, did I actually have any to begin with?)"

    show iroha school_uniform mid_right happy
    with dissolve
    show head iroha school_uniform face_right happy
    voice "audio/voice/03/IR/02/IR/ir010.ogg"
    iroha "Eh? Hm... Well, that's true. It's actually one of the things I'm glad didn't change."

    show iroha school_uniform mid_center happy
    with dissolve
    show head iroha school_uniform face_center happy
    voice "audio/voice/03/IR/02/IR/ir011.ogg"
    iroha "Publicly showing off that we're dating might dreg up all kinds of things... The Service Club I honestly loved is back to how it was and I've got senpai by my side..."

    show iroha school_uniform mid_center vhappy
    with dissolve
    show head iroha school_uniform face_center vhappy
    voice "audio/voice/03/IR/02/IR/ir012.ogg"
    iroha "So I'm actually really content right now."

    hide head
    voice "audio/voice/03/IR/02/HA/ha008.ogg"
    hachiman "I see. That's what matters."

    "Isshiki's gentle smile baited a smile out of myself."

    "I didn't say it, but in my mind, I thought as long as she's happy, I'm happy."

    "What I did at the Valentine's event was the right thing to do and I'm fully realizing that now. I'm glad I didn't leave her alone."

    return
