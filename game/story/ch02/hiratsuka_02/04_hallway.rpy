label ch02_hiratsuka_02_hallway:
    stop music fadeout 0.4
    play music "audio/bgm/bgm17_unusually_lively_loop.ogg"
    window auto hide Dissolve(0.4)
    scene bg school_hallway day
    show meguri school_uniform mid_center happy at kan_ch01_stand(960) zorder 3
    with Fade(0.4, 2.2, 0.4)
    pause 0.2
    window auto show Dissolve(0.4)
    voice "audio/voice/02/SIZ/02/HA/ha041.ogg"
    hachiman "Shiromeguri-senpai? What are you doing here?"

    show head meguri school_uniform face_center happy
    voice "audio/voice/02/SIZ/02/ME/me000.ogg"
    meguri "Ah, Hikigaya-kun! I'll be reading the formal reply as the representative of the graduates, so that's kind of why I'm here."

    hide head
    voice "audio/voice/02/SIZ/02/HA/ha042.ogg"
    hachiman "That's tough."

    hachiman "(So Meguri-senpai is reading the formal address... That'll definitely move me to tears... I can already feel the waterworks kicking in...)"

    show meguri school_uniform mid_center sad
    with dissolve
    show head meguri school_uniform face_center sad
    voice "audio/voice/02/SIZ/02/ME/me001.ogg"
    meguri "I think you guys have it worse than me. I heard about it from -Hiratsuka-sensei earlier."

    show meguri school_uniform mid_center happy
    with dissolve
    show head meguri school_uniform face_center happy
    voice "audio/voice/02/SIZ/02/ME/me002.ogg"
    meguri "You're preparing a stage event, right? Is it going good?"

    hide head
    voice "audio/voice/02/SIZ/02/HA/ha043.ogg"
    hachiman "It's going alright, but it's pretty slow. We have a bunch of people helping us, so it should work out somehow."

    show meguri school_uniform mid_center vhappy
    with dissolve
    show head meguri school_uniform face_center vhappy
    voice "audio/voice/02/SIZ/02/ME/me003.ogg"
    meguri "I see, that's great! Yeah, it'll be alright! You guys can do it! No way you can't if you're together! Do your best! I'll be rooting for you!"

    hide head
    voice "audio/voice/02/SIZ/02/HA/ha044.ogg"
    hachiman "R-Right..."

    hachiman "(Ah, my HP bar is full now. If we make a \"You're doing your best! Megurin-power(star)!\" type of drug commercial, there's no doubt in my mind it'll be a hit. Going national isn't just a dream.)"

    hachiman "(No, I don't want Meguri-senpai to go far away... I don't want her to graduate either. That's asking too much though.)"

    voice "audio/voice/02/SIZ/02/HA/ha045.ogg"
    hachiman "Hah..."

    show meguri school_uniform mid_center sad
    with dissolve
    show head meguri school_uniform face_center sad
    voice "audio/voice/02/SIZ/02/ME/me004.ogg"
    meguri "Are you okay, Hikigaya-kun? You look really tired somehow..."

    hide head
    voice "audio/voice/02/SIZ/02/HA/ha046.ogg"
    hachiman "Hah... Ah, no, it's nothing. I'm fine, good as always."

    show meguri school_uniform mid_center happy
    with dissolve
    show head meguri school_uniform face_center happy
    voice "audio/voice/02/SIZ/02/ME/me005.ogg"
    meguri "Yeah? Don't try too hard. If you were to collapse, everybody would be worried. Me too of course."

    stop music fadeout 0.4
    hide head
    hachiman "(Meguri-senpai... too? Damn, why didn't I record that!? Whatever hardships life might throw at me, if I just had that one line recorded, I feel like I could get over anything!)"

    voice "audio/voice/02/SIZ/02/HA/ha047.ogg"
    hachiman "Roger that. I'll be careful."

    show meguri school_uniform mid_center vhappy
    with dissolve
    show head meguri school_uniform face_center vhappy
    voice "audio/voice/02/SIZ/02/ME/me006.ogg"
    meguri "Yeah! See you later!"

    window auto hide Dissolve(0.4)
    hide meguri
    with Dissolve(0.3)
    pause 0.7
    hide head
    return
