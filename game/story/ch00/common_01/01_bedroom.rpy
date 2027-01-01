# Hachiman's bedroom: Komachi, the album, the memory of the club.
label ch00_common_01_bedroom:
    window auto hide
    stop music
    scene bg hachiman_room night with Fade(0.5, 1.0, 0.5)

    window auto show Dissolve(time=0.2)
    play sound "audio/sfx/interactions/se01_07_page_turn.ogg"
    $renpy.pause(delay=.5, hard=False)
    voice "audio/voice/00/CMM/01/HA/ha000.ogg"
    hachiman "「…………」"
    
    play audio "audio/sfx/doors/se04_13_door_knock.ogg"
    $renpy.pause(delay=.25)
    show head komachi home with dissolve
    voice "audio/voice/00/CMM/01/KO/ko000.ogg"
    komachi "Onii-chan? I'm coming in."

    window auto hide dissolve
    pause 1
    play music "audio/bgm/bgm61_whoever_has_fun_wins_loop.ogg"
    show komachi home mid_left at kan_stand, KanEnterRight(2)
    with Pause(0.5)
    pause 0.5

    hide head
    voice "audio/voice/00/CMM/01/HA/ha001.ogg"
    hachiman "Sure. What's up, Komachi?"

    show head komachi home face_center happy
    show komachi mid_center happy with dissolve
    $ kan_face_at(3.5, "komachi annoyed")
    voice "audio/voice/00/CMM/01/KO/ko001.ogg"
    komachi "I was wondering how your packing was going... And you've gotten nowhere with it. The movers are coming tomorrow, you know?"

    hide head
    voice "audio/voice/00/CMM/01/HA/ha002.ogg"
    hachiman "I know that, but... You're wrong, Komachi."

    show head komachi home face_left frown
    show komachi mid_left frown with dissolve
    voice "audio/voice/00/CMM/01/KO/ko002.ogg"
    komachi "And what am I getting wrong exactly?"

    hide head
    voice "audio/voice/00/CMM/01/HA/ha003.ogg"
    hachiman "I'm doing that thing, right? Where you suddenly want to read a book you've read again, or play a game or go for a walk in the middle of cleaning or before a test."

    show head komachi home face_left unimpressed
    show komachi mid_left unimpressed with dissolve
    voice "audio/voice/00/CMM/01/KO/ko003.ogg"
    komachi "I get it, but that's just escapism, Onii-chan. And you just basically told me you're slacking off."

    hide head
    voice "audio/voice/00/CMM/01/HA/ha004.ogg"
    hachiman "I'm not slacking, I'm taking a break. You need breaks no matter what you do."

    show head komachi home face_center unimpressed
    show komachi mid_center unimpressed with dissolve
    voice "audio/voice/00/CMM/01/KO/ko004.ogg"
    komachi "Hah... Onii-chan. You're gonna be in college, so you'd better give up the habit of denying everything. It's not a good look."

    hide head
    voice "audio/voice/00/CMM/01/HA/ha005.ogg"
    hachiman "R-Right. Eh, aren't you being a bit harsh?"

    show head komachi home face_center frown
    show komachi mid_center frown with dissolve
    voice "audio/voice/00/CMM/01/KO/ko005.ogg"
    komachi "I'm saying it for your sake, Onii-chan. You're gonna be living on your own from now on, so Komachi won't be there to look after you."

    $ kan_face_at(10.1, "komachi happy")
    voice "audio/voice/00/CMM/01/KO/ko006.ogg"
    komachi "Besides, you seem like you'd think cooking is a drag and eat cup ramen all day... I'm worried about you, so I'll come visit from time to time. Ah, that was high in Komachi points!"

    hide head
    voice "audio/voice/00/CMM/01/HA/ha006.ogg"
    hachiman "It wasn't. But instead of a wife regularly visiting me, I get a little sister... Nice, by all means, please do.\n{i}{size=-8}T/N: Kayoi Tzuma - Common idiom, wife that lives separately, but visits her husband regularly.{/size}{/i}"

    scene bg hachiman_room night at kan_cam(1.5, 400, 87)
    show komachi home near_left unimpressed
    with dissolve
    show head komachi home face_left unimpressed
    voice "audio/voice/00/CMM/01/KO/ko007.ogg"
    komachi "……………… Haaaah"

    hide head
    voice "audio/voice/00/CMM/01/HA/ha007.ogg"
    hachiman "Hey, come on, say something. Stop sighing, please? Think of that as just one of those over the top jokes Onii-chan makes."

    scene bg hachiman_room night
    show komachi home mid_center unimpressed
    with dissolve
    show head komachi home face_center unimpressed
    voice "audio/voice/00/CMM/01/KO/ko008.ogg"
    komachi "Forget about it. What were you reading?"

    hide head
    voice "audio/voice/00/CMM/01/HA/ha008.ogg"
    hachiman "Hm? Well, I wouldn't say reading... I was looking at the graduation album."

    show head komachi home face_center surprised
    show komachi mid_center surprised with dissolve
    $ kan_face_at(5.8, "komachi pout")
    voice "audio/voice/00/CMM/01/KO/ko009.ogg"
    komachi "Eh? The same Onii-chan that once sulked and claimed that school was just a miniature of society!? *Sob* To think humanity finally blossomed in Onii-chan...!"

    hide head
    voice "audio/voice/00/CMM/01/HA/ha009.ogg"
    hachiman "Hey, could you not make it sound like I wasn't human up until now?"

    show head komachi home face_left happy
    show komachi mid_left happy with dissolve
    voice "audio/voice/00/CMM/01/KO/ko010.ogg"
    komachi "I see though... I guess you must've had a pretty good time in high school when even you look back on it, Onii-chan."

    stop music fadeout 1.0
    hide head
    voice "audio/voice/00/CMM/01/HA/ha010.ogg"
    hachiman "「…………」"

    play music "audio/bgm/bgm62_savoring_this_joy_loop.ogg"
    scene bg hachiman_room night at kan_cam(2.0, 960, 230) with Dissolve(1)
    pause 0.8
    "As she said that, I looked down at the album."
    "It was the page where every club had a picture together. On the very bottom it said \"The Service Club\" and there was a picture of me, Yukinoshita and Yuigahama."
    "Although it was just a picture of the usual suspects in the usual room, it made feelings that I can't describe with words rise up in my chest."
    "We can no longer go back to that place, spend time together or share that \"something\" between us."
    "With that said, strangely enough, I didn't feel any regret or sadness."
    scene black with eye_close
    "And even though it hasn't even been a month since we graduated, a sense of nostalgia washed over me."
    "The Service Club we didn't even spend 2 years in. It held the meaning to all three of us seeing each other."
    "Now the time I spent there has turned into an irreplaceable memory."
    "I haven't looked at a graduation album since ever, but it's left enough of an impression on me to make me want to open it myself."

    scene bg sky night with eye_open
    voice "audio/voice/00/CMM/01/HA/ha011.ogg"
    hachiman "Well, it was surprisingly decent..."
    return
