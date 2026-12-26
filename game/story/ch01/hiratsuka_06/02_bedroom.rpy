label ch01_hiratsuka_06_bedroom:
    window auto hide Dissolve(0.5)
    pause 0.2
    scene black
    with Dissolve(0.5)
    pause 1.2
    scene bg hachiman_room night
    with Dissolve(0.5)
    window auto show Dissolve(0.5)
    voice "audio/voice/01/SIZ/06/HA/ha009.ogg"
    hachiman "Hah... I'm tired."

    window auto hide Dissolve(0.5)
    pause 0.8
    play music "audio/bgm/bgm66_all_i_can_do_is_wish_loop.ogg"
    scene bg hachiman_room night at kan_cam(1.5, 13.33, 113.3)
    with Dissolve(0.5)
    pause 0.1
    window auto show Dissolve(0.5)
    voice "audio/voice/01/SIZ/06/HA/ha010.ogg"
    hachiman "Still, this might be our last year with Hiratsuka-sensei, huh..."

    hachiman "(She's helped me with a lot... and she's put me up to bothersome things just as much.)"

    "But the unshakable reality is that I am who I am now because of her."

    "I'm worried about what'll happen after I'm not there anymore... That's what Hiratsuka-sensei said. That basically means we're still immature enough to worry Hiratsuka-sensei."

    "And sure enough, time won't stop for us and our imminent farewells are coming ever closer."

    "In that case..."

    window auto hide Dissolve(0.5)
    pause 1.2
    scene bg sky night
    with Dissolve(0.5)
    pause 0.2
    window auto show Dissolve(0.5)
    voice "audio/voice/01/SIZ/06/HA/ha011.ogg"
    hachiman "In that case, what should I do..."

    window auto hide Dissolve(0.5)
    pause 0.2
    stop music fadeout 1.0
    scene black
    with Dissolve(0.5)
    pause 2.0
    return
