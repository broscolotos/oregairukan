label ch01_saki_05:
    window auto hide
    play music "audio/bgm/bgm61_whoever_has_fun_wins_loop.ogg"
    scene bg zoo_path evening
    show keika hoodie_coat mid_center happy at kan_ch01_stand(960) zorder 3
    show saki coat mid_center pout at kan_ch01_stand(426) zorder 2
    show komachi coat mid_left happy at kan_ch01_stand(1494) zorder 1
    with dissolve
    voice "audio/voice/01/SAK/05/HA/ha000.ogg"
    hachiman "Now, we've spun the whole zoo, so I think we should finish up."

    show head saki coat face_center pout
    voice "audio/voice/01/SAK/05/SAK/sak000.ogg"
    saki "Yeah."

    show komachi coat mid_left vhappy
    with dissolve
    show head komachi coat face_left vhappy
    voice "audio/voice/01/SAK/05/KO/ko000.ogg"
    komachi "That was so fun~! Today feels like it passed by so fast."

    hide head
    voice "audio/voice/01/SAK/05/HA/ha001.ogg"
    hachiman "How do you feel, Komachi? Did this freshen you up a bit?"

    show komachi coat mid_left happy
    with dissolve
    show head komachi coat face_left happy
    voice "audio/voice/01/SAK/05/KO/ko001.ogg"
    komachi "Yeah, it did. This is what I needed to get this exam thing done."

    hide head
    voice "audio/voice/01/SAK/05/HA/ha002.ogg"
    hachiman "That's good."

    show head saki coat face_center pout
    voice "audio/voice/01/SAK/05/SAK/sak001.ogg"
    saki "Come on, Kei-chan. Let's go home."

    show keika hoodie_coat mid_center frown
    with dissolve
    show head keika hoodie_coat face_center frown
    voice "audio/voice/01/SAK/05/KYO/kyo000.ogg"
    keika "No... I want to watch the animals a bit more."

    hide head
    voice "audio/voice/01/SAK/05/HA/ha003.ogg"
    hachiman "Figures Kei-chan would be tired already."

    show saki coat mid_center annoyed
    with dissolve
    show head saki coat face_center annoyed
    voice "audio/voice/01/SAK/05/SAK/sak002.ogg"
    saki "Looks like it. It's our first trip somewhere in a bit, so she was more excited than usual."

    show komachi coat mid_left vhappy
    with dissolve
    show head komachi coat face_left vhappy
    voice "audio/voice/01/SAK/05/KO/ko002.ogg"
    komachi "Keika-chan looks like she might doze off any second now... So cute."

    hide head
    voice "audio/voice/01/SAK/05/HA/ha004.ogg"
    hachiman "She might trip and fall like that..."

    show saki coat mid_center pout
    with dissolve
    show head saki coat face_center pout
    $ kan_face_at(2.4, "saki happy")
    voice "audio/voice/01/SAK/05/SAK/sak003.ogg"
    show saki speaking
    saki "I know, it'll be fine. Kei-chan, want to get on my shoulders?"
    show saki -speaking

    show head keika hoodie_coat face_center frown
    voice "audio/voice/01/SAK/05/KYO/kyo001.ogg"
    keika "Yeah..."

    play sound "audio/sfx/interactions/se01_12_item_hand_over.ogg"
    hide keika
    show saki coat mid_center pout at kan_ch01_stand(552) zorder 3
    show komachi coat mid_left happy at kan_ch01_stand(1368) zorder 2
    with dissolve
    hide head
    voice "audio/voice/01/SAK/05/HA/ha005.ogg"
    hachiman "Oh, right. Kawasaki. I got an e-mail from Yukinoshita and the others earlier..."

    voice "audio/voice/01/SAK/05/HA/ha006.ogg"
    hachiman "They're going to a big bathhouse now to relax and report on their progress. Are you coming?"

    show saki coat mid_center annoyed
    with dissolve
    show head saki coat face_center annoyed
    voice "audio/voice/01/SAK/05/SAK/sak004.ogg"
    saki "A big bathhouse?"

    hide head
    voice "audio/voice/01/SAK/05/HA/ha007.ogg"
    hachiman "They said they wanted to go for a stone sauna. Well, think of it as a kind of premature celebration party."

    show komachi coat mid_center surprised
    with dissolve
    show head komachi coat face_center surprised
    voice "audio/voice/01/SAK/05/KO/ko003.ogg"
    komachi "Onii-chan... celebration party? Is it raining frogs tomorrow?"

    hide head
    hachiman "(Komachi-chan? I understand the sentiment, but you don't have to be that shocked.)"

    show saki coat mid_center worried
    with dissolve
    show head saki coat face_center worried
    voice "audio/voice/01/SAK/05/SAK/sak005.ogg"
    saki "I'll have to pass. Going with Keika on my shoulders is kind of... you know and I have to go home and make dinner."

    hide head
    voice "audio/voice/01/SAK/05/HA/ha008.ogg"
    hachiman "I see. Well, figures. Anyway, good work today. Thank you for helping."

    show saki coat mid_center pout
    show komachi coat mid_center happy
    with dissolve
    show head saki coat face_center pout
    voice "audio/voice/01/SAK/05/SAK/sak006.ogg"
    saki "It's fine, don't sweat it. Sorry, but could you handle the reporting part?"

    hide head
    voice "audio/voice/01/SAK/05/HA/ha009.ogg"
    hachiman "Yeah, I got it. We ended up walking the same route anyway, so there should be no problem."

    show head saki coat face_center pout
    voice "audio/voice/01/SAK/05/SAK/sak007.ogg"
    saki "Alright. We'll get going then. Look, Kei-chan. Say bye-bye."

    show head keika hoodie_coat face_center sad
    voice "audio/voice/01/SAK/05/KYO/kyo002.ogg"
    keika "Bye-bye..."

    hide head
    voice "audio/voice/01/SAK/05/HA/ha010.ogg"
    hachiman "Yeah, take care."

    show komachi coat mid_left vhappy
    with dissolve
    show head komachi coat face_left vhappy
    voice "audio/voice/01/SAK/05/KO/ko004.ogg"
    komachi "Goodbye, Keika-chan, Saki-san!"

    window auto hide Dissolve(0.3)
    play sound "audio/sfx/steps/se00_03_walking_away_2.ogg"
    hide saki
    hide komachi
    with dissolve
    pause 1.2
    hide saki
    show komachi coat mid_center happy at kan_ch01_stand(960) zorder 3
    with dissolve
    show head komachi coat face_center happy
    voice "audio/voice/01/SAK/05/KO/ko005.ogg"
    komachi "Let's go too then, Onii-chan!"

    hide head
    voice "audio/voice/01/SAK/05/HA/ha011.ogg"
    hachiman "Sure... Wait, wait. You said that so naturally I almost went along with it. Eh? You're going, too?"

    show head komachi coat face_center happy
    voice "audio/voice/01/SAK/05/KO/ko006.ogg"
    komachi "Of course I am! It's been a while and I want to see Yukino-san and Yui-san, too!"

    hide head
    voice "audio/voice/01/SAK/05/HA/ha012.ogg"
    hachiman "You met them on New Years, so I don't think it's really been that long. Are you good on your studies?"

    show komachi coat mid_left sad
    with dissolve
    show head komachi coat face_left sad
    voice "audio/voice/01/SAK/05/KO/ko007.ogg"
    komachi "Yeah. Even if I went home, I'd be tired and I'd probably fall asleep. I'll study from tomorrow."

    hide head
    voice "audio/voice/01/SAK/05/HA/ha013.ogg"
    hachiman "That's what they all say..."

    show head komachi coat face_left sad
    voice "audio/voice/01/SAK/05/KO/ko008.ogg"
    komachi "Besides, I came here to do volunteer work, but I ended up just having fun..."

    show komachi coat mid_center happy
    with dissolve
    show head komachi coat face_center happy
    voice "audio/voice/01/SAK/05/KO/ko009.ogg"
    komachi "To give a good answer at my interview, I'll do a little research and hear what Yukino-san and Yui-san did for theirs."

    hide head
    voice "audio/voice/01/SAK/05/HA/ha014.ogg"
    hachiman "Well, if you're gonna do that..."

    show komachi coat mid_left vhappy
    with dissolve
    show head komachi coat face_left vhappy
    voice "audio/voice/01/SAK/05/KO/ko010.ogg"
    komachi "Yay! Then let's hurry up and go, Onii-chan!"

    hide head
    window auto hide Dissolve(0.3)
    pause 0.5
    play sound "audio/sfx/steps/se00_11_group_walking_away_2_ringing.ogg"
    scene bg sky day
    with Dissolve(0.5)
    pause 4.0
    stop music fadeout 1.0
    scene black
    with Dissolve(0.5)
    pause 1.0
    return
