label ch03_common_02_sauna:
    stop music fadeout 0.4
    scene black
    with dissolve
    pause 1.3
    scene bg food_court day
    with dissolve
    pause 1.0
    play sound "audio/sfx/atmospheric/se02_06_sauna_steam_hiss.ogg"
    scene ev sauna_boys a
    with Fade(0.5, 1.4, 0.5, color="#fff")
    hide head
    play music "audio/bgm/bgm17_unusually_lively_loop.ogg"
    voice "audio/voice/03/CMM/02/HA/ha002.ogg"
    hachiman "...So it's us again."

    voice "audio/voice/03/CMM/02/HY/hy000.ogg"
    hayama "I guess this makes all the guys that were at the karaoke earlier."

    voice "audio/voice/03/CMM/02/ZA/za000.ogg"
    zaimokuza "Are you dissatisfied, Hachiman?"

    voice "audio/voice/03/CMM/02/HA/ha003.ogg"
    hachiman "You're the number one reason I'm dissatisfied."

    voice "audio/voice/03/CMM/02/ZA/za001.ogg"
    zaimokuza "H-Hachiman? Don't you think that's a bit much even for your standards...?"

    voice "audio/voice/03/CMM/02/SAI/sai000.ogg"
    saika "Hachiman? I think that was mean too. Stop."

    voice "audio/voice/03/CMM/02/HA/ha004.ogg"
    hachiman "R-Right... Sorry, Zaimokuza."

    voice "audio/voice/03/CMM/02/ZA/za002.ogg"
    zaimokuza "Hmph, if you know you're wrong, then fine. Unlike you, I'm tolerant. I suppose I'll accept your apology!"

    hachiman "(He's so fucking annoying... But I got scolded by Totsuka.)"

    scene ev sauna_boys a at kan_cam_pan(1.0, 0, 0, 1.4, 17, 0, 0.5)
    pause 0.5
    voice "audio/voice/03/CMM/02/SAI/sai001.ogg"
    saika "Fuh... The bedrock bath was cool, but this is nice too, huh, Hachiman?"

    voice "audio/voice/03/CMM/02/HA/ha005.ogg"
    hachiman "You got that right."

    hachiman "(Personally, I welcome bedrock baths or saunas with open arms if I'm with Totsuka. Why don't we try mixed bathing next time, Totsuka? We'll do mixed bathing, right?)"

    hachiman "(I wanna try mixed bathing... Wait, Totsuka's a guy... Hah, he's a guy...)"

    voice "audio/voice/03/CMM/02/SAI/sai002.ogg"
    saika "Hachiman, are you okay? Your face is kind of red."

    show ev sauna_boys a at kan_cam_pan(1.4, 17, 0, 1.4, 446, 0, 0.5)
    pause 0.5
    voice "audio/voice/03/CMM/02/ZA/za003.ogg"
    zaimokuza "Hah, feeling dizzy already are we? How pathe...tic... Hikiga... ya... Hachi... man..."

    voice "audio/voice/03/CMM/02/HA/ha006.ogg"
    hachiman "My blood just started circulating, Totsuka. If I start to feel dizzy, I'll start looking like Zaimokuza."

    show ev sauna_boys a at kan_cam_pan(1.4, 446, 0, 1.4, 17, 297, 0.5)
    pause 0.5
    voice "audio/voice/03/CMM/02/HY/hy001.ogg"
    hayama "You're not just grinning and bearing, are you, Hikigaya?"

    voice "audio/voice/03/CMM/02/HA/ha007.ogg"
    hachiman "'Course not. I love myself. If I start getting dizzy, I'll be long gone."

    voice "audio/voice/03/CMM/02/HY/hy002.ogg"
    hayama "I see."

    show ev sauna_boys a at kan_cam_pan(1.4, 17, 297, 1.4, 446, 297, 0.5)
    pause 0.5
    voice "audio/voice/03/CMM/02/TO/to000.ogg"
    tobe "What, you're all just getting started, are you?"

    voice "audio/voice/03/CMM/02/TO/to001.ogg"
    tobe "Then we can turn it up and just throw some water on the rocks, you know? What's it called? It sounded like a super cool name in a fighting game..."

    voice "audio/voice/03/CMM/02/HY/hy003.ogg"
    hayama "A löyly?"

    voice "audio/voice/03/CMM/02/TO/to002.ogg"
    tobe "Right, löyly! 'Course you'd know, Hayato-kun!"

    voice "audio/voice/03/CMM/02/TO/to003.ogg"
    tobe "So... we'll take this water and... throw!"

    voice "audio/voice/03/CMM/02/HY/hy004.ogg"
    hayama "Huh? Wait, Tobe!"

    play sound "audio/sfx/random/se10_326_ladle_splash.ogg"
    play music "audio/bgm/bgm45_sometimes_running_wild_helps_loop.ogg"
    scene ev sauna_boys b
    with dissolve
    voice "audio/voice/03/CMM/02/TO/to004.ogg"
    tobe "There we go! Löyly! Löyly!"

    voice "audio/voice/03/CMM/02/HY/hy005.ogg"
    hayama "Gh, that's hot!"

    voice "audio/voice/03/CMM/02/HA/ha008.ogg"
    hachiman "The heatwaves! They're here!"

    voice "audio/voice/03/CMM/02/ZA/za004.ogg"
    zaimokuza "What's this burning sensation!? Was this sauna not at full power yet!?"

    voice "audio/voice/03/CMM/02/TO/to005.ogg"
    tobe "Then I have to wave the towel, right? The out-safe!?"

    voice "audio/voice/03/CMM/02/HA/ha009.ogg"
    hachiman "It's called an aufguss!"

    voice "audio/voice/03/CMM/02/TO/to006.ogg"
    tobe "Exactly! Hubmanguss!"

    scene ev sauna_boys b at kan_cam(1.3, 329.2, 1.538)
    with dissolve
    play sound "audio/sfx/interactions/se01_313_water_splash.ogg"
    scene ev sauna_boys b at kan_cam_bob(1.3, 329, 2, 171, 0.27)
    pause 1.1
    voice "audio/voice/03/CMM/02/SAI/sai003.ogg"
    saika "「うわあ！」"

    voice "audio/voice/03/CMM/02/ZA/za005.ogg"
    zaimokuza "The heatwaves! The heatwaves...!"

    scene ev sauna_boys b
    with dissolve
    voice "audio/voice/03/CMM/02/HA/ha010.ogg"
    hachiman "Ah! This is the stuff..."

    voice "audio/voice/03/CMM/02/ZA/za006.ogg"
    zaimokuza "Ah... I see the light... The light... Become the light~"

    voice "audio/voice/03/CMM/02/HY/hy006.ogg"
    hayama "Tobe, timeout, timeout!"

    return
