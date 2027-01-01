label ch03_saki_01:
    window auto hide
    play music "audio/bgm/bgm61_whoever_has_fun_wins_loop.ogg"
    scene bg school_road day
    with dissolve
    "Destiny is a weird thing. Due to some kind of cause and effect, ever since the Valentine's event, I feel like me and Kawasaki have only had more reasons to hang out."

    "{size=-3}We somehow get a conversation going, I use an excuse like I want to see Keika's face and visit them and somehow end up getting treated to dinner, and then we somehow end up studying together for exams and so on.{/size}"

    "All of that piles up and little by little, before I even know it, having Kawasaki by my side is now normal."

    "And seeing this unfold before her..."

    window auto hide
    pause 0.5
    scene bg school_road day at kan_cam(1.5, 413.3, 0)
    show komachi sobu_uniform near_center angry at kan_ch01_stand(960) zorder 3
    with dissolve
    show head komachi sobu_uniform face_center angry
    voice "audio/voice/03/SAK/01/KO/ko000.ogg"
    komachi "Onii-chan... are you and Saki-san actually dating?"

    hide head
    voice "audio/voice/03/SAK/01/HA/ha000.ogg"
    hachiman "No, we're not dating, but..."

    show head komachi sobu_uniform face_center angry
    voice "audio/voice/03/SAK/01/KO/ko001.ogg"
    komachi "I see... Then you're just about to start dating."

    hide head
    voice "audio/voice/03/SAK/01/HA/ha001.ogg"
    hachiman "Eh? You think?"

    show komachi sobu_uniform near_center sad
    with dissolve
    show head komachi sobu_uniform face_center sad
    voice "audio/voice/03/SAK/01/KO/ko002.ogg"
    komachi "Dunno. What do you think rather?"

    hide head
    voice "audio/voice/03/SAK/01/HA/ha002.ogg"
    hachiman "Even if you ask me... I mean, I don't know..."

    show komachi sobu_uniform near_left unimpressed
    with dissolve
    show head komachi sobu_uniform face_left unimpressed
    voice "audio/voice/03/SAK/01/KO/ko003.ogg"
    komachi "Wow, so vague! That kind of halfway stuff is the worst! That was low in Komachi points."

    hide head
    "She's right. It is halfway."

    window auto hide
    pause 0.3
    "Even though our relationship is pretty vague like that, we get along quite well."

    scene bg sky day
    with dissolve
    "Spring came, summer came, autumn came, winter came."

    "And a little bit more time passed."

    stop music fadeout 1.0
    scene black
    with Dissolve(0.5)
    pause 2.5
    return
