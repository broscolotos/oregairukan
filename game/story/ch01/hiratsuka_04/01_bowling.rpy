label ch01_hiratsuka_04_bowling:
    window auto hide
    window show
    scene bg chiba_station day
    show hiratsuka home mid_center happy at kan_ch01_stand(960) zorder 3
    with Dissolve(0.25)
    window auto
    voice "audio/voice/01/SIZ/04/HA/ha023.ogg"
    hachiman "How about bowling? Even a single game sounds like it'd be good exercise."

    show head hiratsuka home face_center happy
    voice "audio/voice/01/SIZ/04/SIZ/siz022.ogg"
    hiratsuka "Mhm... sounds good. You look like you'd put up a good fight."

    hide head
    voice "audio/voice/01/SIZ/04/HA/ha024.ogg"
    hachiman "How did you get that impression? I kind of get where you're coming from though."

    voice "audio/voice/01/SIZ/04/HA/ha025.ogg"
    hachiman "By the way, how good are you at bowling, sensei?"

    show hiratsuka home mid_left happy
    with dissolve
    show head hiratsuka home face_left happy
    voice "audio/voice/01/SIZ/04/SIZ/siz023.ogg"
    hiratsuka "I dabbled in it in my college days. When I started working... Well, I had some chances to go."

    hide head
    voice "audio/voice/01/SIZ/04/HA/ha026.ogg"
    hachiman "Will you be alright? When you're of age, exercising when you haven't in a while could be damaging..."

    show hiratsuka home mid_left angry with dissolve
    pause 0.25
    play sound "audio/sfx/interactions/se01_82_bowling_pin_hit.ogg"
    hide head
    with hpunch
    pause 0.225
    with dissolve
    voice "audio/voice/01/SIZ/04/HA/ha027.ogg"
    hachiman "Ow!"

    show hiratsuka home mid_center frown
    with dissolve
    show head hiratsuka home face_center frown
    voice "audio/voice/01/SIZ/04/SIZ/siz024.ogg"
    hiratsuka "Hey, don't treat me like I'm old. Besides, you don't have to throw in bowling with all your strength to get points, so there's no problem even if I'm a bit out of shape."

    hide head
    voice "audio/voice/01/SIZ/04/HA/ha028.ogg"
    hachiman "If you say so sensei, I'm not gonna stop you."

    window auto hide Dissolve(0.5)
    pause 0.6
    scene bg sky day
    with Dissolve(0.5)
    show head hiratsuka home face_center happy
    pause 0.5
    window auto show Dissolve(0.5)
    voice "audio/voice/01/SIZ/04/SIZ/siz025.ogg"
    hiratsuka "This bowling alley... Fufu, it's calling out to me."

    window auto hide Dissolve(0.5)
    scene black
    with Dissolve(0.5)
    play music "audio/bgm/bgm22_youth_comes_with_quarrels_loop.ogg"
    play sound "audio/sfx/vehicle/se06_306_bowling_ball_roll.ogg"
    pause 1.4
    scene ev hiratsuka_bowling d
    with Dissolve(0.5)
    hide head
    pause 0.2
    window auto show Dissolve(0.5)
    voice "audio/voice/01/SIZ/04/SIZ/siz026.ogg"
    hiratsuka "I left one standing! It's been a while, so I'm not as sharp as I used to be..."

    voice "audio/voice/01/SIZ/04/HA/ha029.ogg"
    hachiman "You hit a strike before, so you have one more go, sensei."

    voice "audio/voice/01/SIZ/04/SIZ/siz027.ogg"
    hiratsuka "You don't have to tell me, I know."

    window show
    play sound "audio/sfx/vehicle/se06_305_bowling_ball_drop.ogg"
    scene ev hiratsuka_bowling c
    with Dissolve(0.25)
    window auto
    voice "audio/voice/01/SIZ/04/HA/ha030.ogg"
    hachiman "Sensei. I've been wondering about it for a bit, but why are you wiping the ball every time?"

    window show
    scene ev hiratsuka_bowling a
    with Dissolve(0.25)
    window auto
    voice "audio/voice/01/SIZ/04/SIZ/siz028.ogg"
    hiratsuka "What, you didn't know, Hikigaya? I do this to get some of the wax off of the ball."

    voice "audio/voice/01/SIZ/04/SIZ/siz029.ogg"
    hiratsuka "Straight balls are fine, but if you want to throw even a slight hook shot, you have to wipe off some of the wax, otherwise it won't turn."

    voice "audio/voice/01/SIZ/04/HA/ha031.ogg"
    hachiman "Oh? So what's that platform that blows air for?"

    voice "audio/voice/01/SIZ/04/SIZ/siz030.ogg"
    hiratsuka "It's called a hand dryer. It's used to dry off sweaty hands."

    voice "audio/voice/01/SIZ/04/HA/ha032.ogg"
    hachiman "Hm... Say, you really know your stuff."

    window show
    scene ev hiratsuka_bowling c
    with Dissolve(0.25)
    window auto
    voice "audio/voice/01/SIZ/04/SIZ/siz031.ogg"
    hiratsuka "Y-You think? I think this much is common knowledge."

    voice "audio/voice/01/SIZ/04/HA/ha033.ogg"
    hachiman "I've never heard of common knowledge like that..."

    voice "audio/voice/01/SIZ/04/SIZ/siz032.ogg"
    hiratsuka "Alright, this should do it."

    window show
    scene ev hiratsuka_bowling b
    with Dissolve(0.25)
    window auto
    hachiman "(Now, it's come down to this! Can Hiratsuka strike down this last duckpin!?)"

    window show
    scene ev hiratsuka_bowling e
    with Dissolve(0.25)
    window auto
    voice "audio/voice/01/SIZ/04/SIZ/siz033.ogg"
    hiratsuka "Hah......!"

    hachiman "(There she goes! The ball draws a big arc and... My word, it had too much spin! Down the gutter it goes!)"

    window show
    play sound "audio/sfx/vehicle/se06_307_bowling_pins_scatter.ogg"
    scene ev hiratsuka_bowling d
    with Dissolve(0.25)
    window auto
    voice "audio/voice/01/SIZ/04/SIZ/siz034.ogg"
    hiratsuka "Kh......"

    voice "audio/voice/01/SIZ/04/SIZ/siz035a.ogg"
    hiratsuka "The pin is still there... The pin... by itself... it's still there..."

    voice "audio/voice/01/SIZ/04/SIZ/siz035b.ogg"
    hiratsuka "Fufu, it's like me... At one time, we were all there together, but before I knew it, one disappeared, then another..."

    voice "audio/voice/01/SIZ/04/HA/ha034.ogg"
    hachiman "The trauma switch flipped on all of a sudden... I think it's just a coincidence. Probably. I dunno."

    voice "audio/voice/01/SIZ/04/HA/ha035.ogg"
    hachiman "Your score's over 110, so isn't that good enough? You're well over the average woman."

    voice "audio/voice/01/SIZ/04/SIZ/siz036.ogg"
    hiratsuka "I don't need your consolement. Yours is over 120, Hikigaya."

    voice "audio/voice/01/SIZ/04/HA/ha036.ogg"
    hachiman "Well, I'm a guy after all..."

    voice "audio/voice/01/SIZ/04/SIZ/siz037.ogg"
    hiratsuka "Guh, so this is the superiority complex of the victor..."

    voice "audio/voice/01/SIZ/04/HA/ha037.ogg"
    hachiman "So, what do you want to do? Do you want to continue?"

    window show
    scene ev hiratsuka_bowling e
    with Dissolve(0.25)
    window auto
    voice "audio/voice/01/SIZ/04/SIZ/siz038.ogg"
    hiratsuka "Of course I want to go on. That was one out of three. Basically, the first game was a handicap!"

    voice "audio/voice/01/SIZ/04/HA/ha038.ogg"
    hachiman "Talk about not knowing when to quit... Say, when did we say we're playing three games? Don't we have a reservation at the next restaurant? Are we gonna make it in time?"

    voice "audio/voice/01/SIZ/04/SIZ/siz039.ogg"
    hiratsuka "No point in worrying. There's still a whole lot of time until then."

    voice "audio/voice/01/SIZ/04/SIZ/siz040.ogg"
    hiratsuka "Besides, even if we happened to be late, we can just call them. They'll understand if we're late 10 or 15 minutes."

    voice "audio/voice/01/SIZ/04/HA/ha039.ogg"
    hachiman "Well, if you say so, sensei, then..."

    voice "audio/voice/01/SIZ/04/SIZ/siz041.ogg"
    hiratsuka "Forget that, Hikigaya. I'm not gonna go easy on you next game. Prepare to lose."

    voice "audio/voice/01/SIZ/04/HA/ha040.ogg"
    hachiman "Woah, it's the cute move to look like you're putting up a fight when you don't have any chance of winning. Seeing it IRL is really moving..."

    voice "audio/voice/01/SIZ/04/SIZ/siz042.ogg"
    hiratsuka "Ah, before we get into the next game, I'll go prepare myself. Give me a minute."

    voice "audio/voice/01/SIZ/04/HA/ha041.ogg"
    hachiman "Huh? Wait, sensei?"

    window auto hide Dissolve(0.5)
    scene black
    with Dissolve(0.5)
    pause 0.7
    window auto show Dissolve(0.5)
    voice "audio/voice/01/SIZ/04/HA/ha042.ogg"
    hachiman "It's been a while. Where the hell did she go?"

    voice "audio/voice/01/SIZ/04/SIZ/siz043.ogg"
    hiratsuka "Sorry for the wait."

    voice "audio/voice/01/SIZ/04/HA/ha043.ogg"
    hachiman "Oh, you're back... Wait, what?"

    window auto hide Dissolve(0.5)
    pause 0.6
    play music "audio/bgm/bgm64_escaping_reality_loop.ogg"
    scene ev hiratsuka_bowling f at kan_cam(1.5, 13.33, 353.3)
    with Dissolve(0.5)
    pause 0.7
    show ev hiratsuka_bowling f at kan_cam_pan(1.5, 13.33, 353.3, 1.5, 13.33, 6.67, 1.0)
    pause 2.1
    scene ev hiratsuka_bowling f
    with Dissolve(0.5)
    pause 0.4
    window auto show Dissolve(0.5)
    hachiman "(Her own gloves, shoes, balls... She's totally decked out.)"

    voice "audio/voice/01/SIZ/04/HA/ha044.ogg"
    hachiman "Say, sensei, you told me you don't usually do much bowling, so what's with the full set of equipment?"

    voice "audio/voice/01/SIZ/04/SIZ/siz044.ogg"
    hiratsuka "{size=-3}I just got them out of youthful indiscretion. I thought it was a waste to keep paying this place the management fees for them, so I might just bring them home~ Oh, that was super youthful just now. So youthfully indiscreet.{/size}"

    voice "audio/voice/01/SIZ/04/SIZ/siz045.ogg"
    hiratsuka "Now, let's go onto the second round. It should go without saying, but don't hold back."

    voice "audio/voice/01/SIZ/04/HA/ha045.ogg"
    hachiman "I actually want {i}you{/i} to hold back, sensei..."

    return
