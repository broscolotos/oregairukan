label ch01_iroha_06_bedroom:
    stop music fadeout 0.5
    scene black
    with Dissolve(0.5)
    pause 1.5
    play music "audio/bgm/bgm18_thinking_it_over_loop.ogg"
    scene bg hachiman_room night
    with Dissolve(0.5)
    hachiman "(Ah, I'm beat...)"

    hachiman "(Work was exhausting, but more than that, acting like a mock couple was even more so...)"

    hachiman "(Even though I'm doing this for the status quo of the Service Club, it's a really troublesome deal I agreed to.)"

    hachiman "(I already took a bath too, so I think I'm just gonna crash for today...)"

    "And just as I was getting into bed..."

    play sound "audio/sfx/tech/se03_00l_phone_vibrate_loop.ogg"
    "My phone chimed. I got an e-mail."

    voice "audio/voice/01/IRO/06/HA/ha063.ogg"
    hachiman "Who's e-mailing me at a time like this..."

    window hide
    call screen kan_chapter_chat(ch01_iroha_06_chat, 1)
    window auto

    "It was just a silly, one word message."

    "I have heard that actual couples exchange messages like this just to wish each other goodnight or good morning."

    "And I always thought it was kind of weird that they did that."

    "Now that I've gotten a silly message like this myself though, it's more pleasant than I thought it would be."

    "But we're not a couple. We're supposed to be nothing but partners in crime making people around us think we are one."

    "Confounded, I shook my head."

    scene bg hachiman_room night at kan_cam(2, 250, 220)
    with dissolve
    hachiman "(...How should I even reply to this?)"

    "I entered a message only to delete it more times than I care to admit. I decided I'd just take the safe approach in the end and match her energy."

    "I replied with a simple \"Thanks, you too.\" and finally went to sleep."

    stop music fadeout 1.0
    scene black
    with Dissolve(0.5)
    pause 1.8
    return
