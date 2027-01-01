label ch02_saki_12:
    window auto hide
    play music "audio/bgm/bgm08_morning_comes_over_them_loop.ogg"
    scene bg school_hallway day
    with dissolve
    komachi "(I'm screwed, I'm screwed, I'm screwed, I'm screwed! I'm so nervous!)"

    komachi "(Will Komachi be able to talk normal? What if I bite my tongue on some important part or I create some stupid misunderstanding...)"

    komachi "(\"What's a special skill that you have?\" \"It's committing war crimes against chores!\" What if I say something like that!?)"

    komachi "(What does war crimes against chores even mean? Doesn't that sound like a good thing actually? ...Ugh, no! I don't have time to think about stuff like that!)"

    komachi "(C-Calm down... It'll be 100%% fine. I've studied my ass off for today. Besides, I got some actual receipts like helping with the festival.)"

    play sound "audio/sfx/interactions/se01_10_paper_bag_rustle.ogg"
    komachi "(If I don't make it past, it has to be fate... Still... Yikes, I'm getting a cold sweat... I should have a handkerchief in my bag... Hm?)"

    stop sound
    play ambient "audio/sfx/interactions/se01_12_item_hand_over.ogg" noloop
    komachi "(A charm? And a message card?)"

    stop ambient
    hachiman "(Do your best, Komachi.)"

    voice "audio/voice/02/SAK/12/KO/ko004.ogg"
    komachi "「…………」"

    play sound "audio/sfx/doors/se04_307_club_door_open.ogg"
    voice "audio/voice/02/SAK/12/MAL/xy01000.ogg"
    "Student A" "Excuse me."

    play sound "audio/sfx/doors/se04_309_club_door_close.ogg"
    komachi "(Ah, that's the person that went in before me... Which means...!)"

    show hiratsuka school_uniform mid_left annoyed at kan_ch01_stand(960) zorder 3
    with dissolve
    show head hiratsuka school_uniform face_left annoyed
    voice "audio/voice/02/SAK/12/SIZ/siz000.ogg"
    hiratsuka "Next in line, come up."

    hide head
    voice "audio/voice/02/SAK/12/KO/ko006.ogg"
    komachi "O-Okay!"

    show hiratsuka school_uniform mid_left happy
    with dissolve
    show head hiratsuka school_uniform face_left happy
    voice "audio/voice/02/SAK/12/SIZ/siz001.ogg"
    hiratsuka "Do good in there."

    hide head
    voice "audio/voice/02/SAK/12/KO/ko007.ogg"
    komachi "「…………」"

    hide hiratsuka
    with dissolve
    komachi "(Calm down... First, I have to knock...)"

    play sound "audio/sfx/doors/se04_310_club_door_open_soft.ogg"
    voice "audio/voice/02/SAK/12/MAL/xy04000.ogg"
    "Interviewer A" "Come in."

    voice "audio/voice/02/SAK/12/KO/ko008.ogg"
    komachi "Pardon me."

    scene black
    with Dissolve(0.5)
    play sound "audio/sfx/doors/se04_307_club_door_open.ogg"
    pause 1.4
    scene ev komachi_closeup a
    with Dissolve(0.5)
    voice "audio/voice/02/SAK/12/MAL/xy04001.ogg"
    "Interviewer A" "I see... You've helped with an event that's taking place today..."

    voice "audio/voice/02/SAK/12/KO/ko009.ogg"
    komachi "Yes. I'm sure that the kindergarten pupils are putting up a wonderful show as we speak."

    stop music fadeout 0.4
    voice "audio/voice/02/SAK/12/MAL/xy04002.ogg"
    "Interviewer A" "I'll move on to the next question then. Is there anyone you look up to right now?"

    "I suddenly remember."

    "A day that goes way back. Some day at the zoo. A plushie."

    "And Onii-chan pulling my hand."

    "It's okay, it's okay."

    "He said, back turned to me, pulling me with his little hand. Even though he must've been feeling helpless too."

    hachiman "(Do your best, Komachi.)"

    "I nodded to him in my head and--"

    play music "audio/bgm/bgm42_miracles_are_rare_loop.ogg"
    scene ev komachi_closeup b
    with dissolve
    voice "audio/voice/02/SAK/12/KO/ko010.ogg"
    komachi "The person I look up to... is my big brother."

    voice "audio/voice/02/SAK/12/KO/ko011.ogg"
    komachi "From a society's perspective, my big brother isn't someone that merits much respect. He doesn't have friends, he lacks ambition and is living a sloppy lifestyle."

    voice "audio/voice/02/SAK/12/MAL/xy04003.ogg"
    "Interviewer A" "Hm..."

    voice "audio/voice/02/SAK/12/KO/ko012.ogg"
    komachi "However, that's not all there is to my brother."

    voice "audio/voice/02/SAK/12/MAL/xy04004.ogg"
    "Interviewer A" "「…………」"

    voice "audio/voice/02/SAK/12/KO/ko013.ogg"
    komachi "My brother always thinks about the people around him and takes the fall. He values other people's feelings more than his own. He always looks composed, but he's actually easily hurt."

    voice "audio/voice/02/SAK/12/KO/ko014.ogg"
    komachi "Even still, my brother is a person that thinks about other people first. I have been the person my brother values the most."

    voice "audio/voice/02/SAK/12/KO/ko015.ogg"
    komachi "So even if other people don't know that about him, I do. I know he is as kind as one can be. I know he is as strong as one can be."

    window auto hide
    pause 1.5
    scene bg school_hallway day
    show hiratsuka school_uniform mid_left happy at kan_ch01_stand(960) zorder 3
    with wipe_right_soft
    show head hiratsuka school_uniform face_left happy
    voice "audio/voice/02/SAK/12/SIZ/siz002.ogg"
    hiratsuka "「…………」"

    window auto hide
    pause 0.8
    scene ev komachi_closeup b
    with wipe_left_soft
    hide head
    voice "audio/voice/02/SAK/12/KO/ko016.ogg"
    komachi "So I..."

    voice "audio/voice/02/SAK/12/KO/ko017.ogg"
    komachi "I love my big brother."

    window auto hide
    pause 0.5
    stop music fadeout 1.0
    call kan_eyecatch("blank_a", "hachiman") from ch02_saki_12_eyecatch_hachiman
    return
