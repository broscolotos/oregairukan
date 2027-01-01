label ch01_hiratsuka_03_station:
    window auto hide
    play music "audio/bgm/bgm60_hiratsuka_wreathed_in_smoke_loop.ogg"
    scene bg chiba_station day
    show hiratsuka home mid_left happy at kan_ch01_stand(960) zorder 3
    with Dissolve(0.5)
    pause 0.4
    window auto show Dissolve(0.5)
    "As I headed towards the meet-up location in front of Chiba station, I found that Hiratsuka-sensei had already arrived."

    show head hiratsuka home face_left happy
    voice "audio/voice/01/SIZ/03/SIZ/siz000.ogg"
    hiratsuka "You're here, Hikigaya. Coming right on time is just like you."

    hide head
    voice "audio/voice/01/SIZ/03/HA/ha000.ogg"
    hachiman "And you're pretty early, sensei."

    show hiratsuka home mid_left annoyed
    with dissolve
    show head hiratsuka home face_left annoyed
    voice "audio/voice/01/SIZ/03/SIZ/siz001.ogg"
    hiratsuka "Being five minutes early is only natural for a working member of society. I don't mind you being here on time since you're still a student, but you should remember that for the future."

    hide head
    voice "audio/voice/01/SIZ/03/HA/ha001.ogg"
    hachiman "It's alright. I'm an aspiring fulltime house-husband."

    show hiratsuka home mid_left pout
    with dissolve
    show head hiratsuka home face_left pout
    $ kan_face_at(4.2, "hiratsuka mid_center annoyed")
    voice "audio/voice/01/SIZ/03/SIZ/siz002.ogg"
    hiratsuka "Always the same with you. Well, never mind that. By the way... Mhm."

    hide head
    voice "audio/voice/01/SIZ/03/HA/ha002.ogg"
    hachiman "W-What? Why're you staring at me like that?"

    hachiman "(Eh? She's examining my clothes up and down. Should I have worn something more sophisticated after all?)"

    show hiratsuka home mid_center happy
    with dissolve
    show head hiratsuka home face_center happy
    voice "audio/voice/01/SIZ/03/SIZ/siz003.ogg"
    hiratsuka "Mhm. Well, you look fine."

    hide head
    voice "audio/voice/01/SIZ/03/HA/ha003.ogg"
    hachiman "Did I just get checked out and rated? Besides, what is there to check out when it's me?"

    voice "audio/voice/01/SIZ/03/HA/ha004.ogg"
    hachiman "Is there actually a dress code at the place we're going to?"

    show head hiratsuka home face_center happy
    voice "audio/voice/01/SIZ/03/SIZ/siz004.ogg"
    hiratsuka "Not really. I'd just feel bad for you if you wore something out of place there..."

    hide head
    voice "audio/voice/01/SIZ/03/HA/ha005.ogg"
    hachiman "Seriously? I didn't think you'd take me to something that high-end, so I went more casual."

    show head hiratsuka home face_center happy
    voice "audio/voice/01/SIZ/03/SIZ/siz005.ogg"
    hiratsuka "Well, what you're wearing right now should be fine. Surprisingly, being somewhat deft when it comes to knowing what to wear for what occasion is one of your virtues."

    hide head
    voice "audio/voice/01/SIZ/03/HA/ha006.ogg"
    hachiman "You seriously didn't need to preface that with \"surprisingly\". And \"somewhat deft\" sounds weird... It doesn't feel like praise..."

    show hiratsuka home mid_left happy
    with dissolve
    show head hiratsuka home face_left happy
    voice "audio/voice/01/SIZ/03/SIZ/siz006.ogg"
    hiratsuka "Let's get going then. Come with me."

    hide head
    voice "audio/voice/01/SIZ/03/HA/ha007.ogg"
    hachiman "R-Right..."

    return
