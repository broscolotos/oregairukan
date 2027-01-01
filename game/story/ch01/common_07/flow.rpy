define ch01_common_07_chat = (
    ("yui", 34, 119, 934, 148, "Gotcha! I'll ask about Valentine's all nonchalant! ☆ゞ(o*・ω・)ﾉ"),
    ("hachiman", 273, 357, 182, 112, "ty"),
    ("yui", 475, 560, 526, 110, "Did you get that? Σd(≧▽≦*)"),
)


label ch01_common_07:
    window auto hide
    play music "audio/bgm/bgm41_peaceful_days_are_precious_loop.ogg"
    scene bg classroom day
    with dissolve
    "Class ended and a calm atmosphere enveloped the classroom."

    "I didn't have anything to do, so I was looking at my phone absent-mindedly when I heard Hayama's group talking."

    scene bg classroom day at kan_cam(1.5, 626.7, 246.7)
    show tobe school_uniform mid_center sad at kan_ch01_stand(960) zorder 3
    with dissolve
    show head tobe school_uniform face_center sad
    voice "audio/voice/01/CMM/07/TO/to000.ogg"
    tobe "Man, isn't it getting pretty cold recently? Wasn't there like, global warming? I feel dead. I wanted eternal summer this year."

    hide tobe
    show ebina school_uniform mid_center relieved at kan_ch01_stand(552) zorder 3
    show yumiko school_uniform mid_left unimpressed at kan_ch01_stand(1368) zorder 2
    with dissolve
    show head yumiko school_uniform face_left unimpressed
    voice "audio/voice/01/CMM/07/MIU/mxu000.ogg"
    yumiko "You guys are still good. We girls have to wear skirts. It's stupid cold."

    show ebina school_uniform mid_center happy
    with dissolve
    show head ebina school_uniform face_center happy
    $ kan_face_at(1.9, "ebina vhappy")
    voice "audio/voice/01/CMM/07/EB/eb000.ogg"
    show ebina speaking
    ebina "Right? So to know girls' pain, we should have the guys wear skirts, too! How about it!?"
    show ebina -speaking

    show ebina school_uniform mid_center worried
    with dissolve
    show head ebina school_uniform face_center worried
    voice "audio/voice/01/CMM/07/EB/eb001.ogg"
    ebina "They'll all feel excited looking at each other in skirts and we'll also get to fawn over them blushing! That sounds good, right!?"

    show yumiko school_uniform mid_center pout
    with dissolve
    show head yumiko school_uniform face_center pout
    voice "audio/voice/01/CMM/07/MIU/mxu001.ogg"
    yumiko "Ebina, calm down. Put the mask back on."

    scene bg classroom day
    show hayama school_uniform mid_right happy at kan_ch01_stand(960) zorder 3
    with dissolve
    show head hayama school_uniform face_right happy
    voice "audio/voice/01/CMM/07/HY/hy000.ogg"
    hayama "Judging by previous years, it should get gradually warmer. It'll take just a bit more patience."

    show head yumiko school_uniform face_center sad
    voice "audio/voice/01/CMM/07/MIU/mxu002.ogg"
    yumiko "Yeah, sure, but..."

    scene bg classroom day at kan_cam(1.5, 626.7, 246.7)
    show yui school_uniform mid_right happy at kan_ch01_stand(552) zorder 3
    show yumiko school_uniform mid_center sad at kan_ch01_stand(1368) zorder 2
    with dissolve
    show head yui school_uniform face_right happy
    voice "audio/voice/01/CMM/07/YUI/yui000.ogg"
    yui "True. If I don't wear a lap blanket in class, it gets rough... Oh, I brought pocket heaters, so want to try that, Yumiko?"

    show yumiko school_uniform mid_center vhappy
    with dissolve
    show head yumiko school_uniform face_center vhappy
    voice "audio/voice/01/CMM/07/MIU/mxu003.ogg"
    yumiko "Thanks, Yui. You really came in clutch."

    show head tobe school_uniform face_center happy
    voice "audio/voice/01/CMM/07/TO/to001.ogg"
    tobe "Ah, me too!"

    scene bg classroom day
    show tobe school_uniform mid_center happy at kan_ch01_stand(552) zorder 3
    show yui school_uniform mid_left vhappy at kan_ch01_stand(1368) zorder 2
    with dissolve
    show head yui school_uniform face_left vhappy
    voice "audio/voice/01/CMM/07/YUI/yui001.ogg"
    yui "Here, Tobecchi."

    show tobe school_uniform mid_center vhappy
    with dissolve
    show head tobe school_uniform face_center vhappy
    voice "audio/voice/01/CMM/07/TO/to002.ogg"
    tobe "Thanks! A hand warmer really covers the basis. How do I say this? It warms my heart, I guess? Or I get this really warm feeling in my stomach..."

    show yui school_uniform mid_left surprised
    with dissolve
    show head yui school_uniform face_left surprised
    voice "audio/voice/01/CMM/07/YUI/yui002.ogg"
    yui "Oh, sorry. I already used that one, Tobecchi."

    show tobe school_uniform mid_center sly
    with dissolve
    show head tobe school_uniform face_center sly
    voice "audio/voice/01/CMM/07/TO/to003.ogg"
    tobe "Oh..."

    hide head
    hachiman "(Those guys haven't changed.)"

    show yui school_uniform mid_center happy
    with dissolve
    show head yui school_uniform face_center happy
    voice "audio/voice/01/CMM/07/YUI/yui003.ogg"
    yui "(What about you two, Hayato-kun, Hina? Want a pocket heater?)"

    scene bg classroom day at kan_cam(1.5, 626.7, 246.7)
    show hayama school_uniform mid_center happy at kan_ch01_stand(552) zorder 3
    show ebina school_uniform mid_center happy at kan_ch01_stand(1368) zorder 2
    with dissolve
    show head ebina school_uniform face_center happy
    voice "audio/voice/01/CMM/07/EB/eb002.ogg"
    ebina "I think I'm fine."

    show head hayama school_uniform face_center happy
    voice "audio/voice/01/CMM/07/HY/hy001.ogg"
    hayama "Me too. Thanks for being considerate, Yui."

    scene bg classroom day
    show tobe school_uniform mid_center sly at kan_ch01_stand(960) zorder 3
    with dissolve
    show head tobe school_uniform face_center sly
    voice "audio/voice/01/CMM/07/TO/to004.ogg"
    tobe "Ah... I guess I'm on the already used up vibe. Yeah... No, it's totally fine. I guess it's kind of heart-warming instead..."

    show tobe school_uniform mid_center sly at kan_ch01_stand(552)
    show ebina school_uniform mid_left happy at kan_ch01_stand(1368) zorder 2
    with dissolve
    show head ebina school_uniform face_left happy
    voice "audio/voice/01/CMM/07/EB/eb003.ogg"
    ebina "Say, Tobecchi, if you're cold, there's a better way to warm up."

    show tobe school_uniform mid_center vhappy
    with dissolve
    show head tobe school_uniform face_center vhappy
    $ kan_face_at(3.3, "tobe happy")
    voice "audio/voice/01/CMM/07/TO/to005.ogg"
    show tobe speaking
    tobe "Really!? Come on, say so sooner! So, what is it?"
    show tobe -speaking

    show ebina school_uniform mid_left vhappy
    with dissolve
    show head ebina school_uniform face_left vhappy
    voice "audio/voice/01/CMM/07/EB/eb004.ogg"
    ebina "Fufu. Precisely! It's oshikuramanju!\n\n{i}{size=-8}T/N: children's game where three or more stand back-to-back in a circle and jostle.{/size}{/i}"

    hide head
    voice "audio/voice/01/CMM/07/HA/ha000.ogg"
    hachiman "「…………」"

    show tobe school_uniform mid_center sly
    with dissolve
    show head tobe school_uniform face_center sly
    voice "audio/voice/01/CMM/07/TO/to006.ogg"
    tobe "O-Oh?"

    scene bg classroom day at kan_cam(2, 890, 210)
    show ebina school_uniform near_center vhappy at kan_ch01_stand(960) zorder 3
    with dissolve
    show head ebina school_uniform face_center vhappy
    voice "audio/voice/01/CMM/07/EB/eb005.ogg"
    ebina "With Hayato-kun and Hikitani-kun!"

    hide head
    hachiman "(Guh, I caught a stray bullet... I'll pretend I didn't hear that.)"

    show ebina school_uniform near_left happy
    with dissolve
    show head ebina school_uniform face_left happy
    voice "audio/voice/01/CMM/07/EB/eb006.ogg"
    ebina "I personally want to see Hayato-kun and Hikitani-kun duke it out in an all out oshikuramanju war!"

    show ebina school_uniform near_left vhappy
    with dissolve
    show head ebina school_uniform face_left vhappy
    $ kan_face_at(12.3, "ebina worried")
    voice "audio/voice/01/CMM/07/EB/eb007.ogg"
    show ebina speaking
    ebina "Bump shoulders, backs and butts and get hotter and heavier each time they do, gradually growing more conscious of each other until...! Fufufufu, *slurp*"
    show ebina -speaking

    scene bg classroom day at kan_cam(1.5, 626.7, 246.7)
    show ebina school_uniform mid_left worried at kan_ch01_stand(552) zorder 3
    show yumiko school_uniform mid_center pout at kan_ch01_stand(1368) zorder 2
    with dissolve
    show head yumiko school_uniform face_center pout
    voice "audio/voice/01/CMM/07/MIU/mxu004.ogg"
    yumiko "Ebina, you're drooling. Close your mouth."

    show ebina school_uniform mid_center vhappy
    with dissolve
    show head ebina school_uniform face_center vhappy
    voice "audio/voice/01/CMM/07/EB/eb008.ogg"
    ebina "How about it, Hayato-kun!? What about a oshikuramanju match with Hikitani-kun!?"

    scene bg classroom day
    show hayama school_uniform mid_right relieved at kan_ch01_stand(960) zorder 3
    with dissolve
    show head hayama school_uniform face_right relieved
    voice "audio/voice/01/CMM/07/HY/hy002.ogg"
    hayama "I think I'll pass. Running is enough if you want to warm up."

    show hayama school_uniform mid_right happy
    with dissolve
    show head hayama school_uniform face_right happy
    voice "audio/voice/01/CMM/07/HY/hy003.ogg"
    hayama "Besides, if we're gonna do it, it'd be better to do it with the soccer club. It'll contribute to our physical training."

    scene bg classroom day at kan_cam(1.5, 626.7, 246.7)
    show ebina school_uniform mid_center pout at kan_ch01_stand(552) zorder 3
    show yumiko school_uniform mid_center vhappy at kan_ch01_stand(1368) zorder 2
    with dissolve
    show head ebina school_uniform face_center pout
    voice "audio/voice/01/CMM/07/EB/eb009.ogg"
    ebina "Under the pretext of physical training, the soccer club gets to jostle Hayato-kun!?"

    show yumiko school_uniform mid_center pout
    with dissolve
    show head yumiko school_uniform face_center pout
    voice "audio/voice/01/CMM/07/MIU/mxu005.ogg"
    yumiko "Ebina, you're cute if you just act normal, so put your social mask back on."

    scene bg sky day with Dissolve(1)
    show saika athletic near_center vhappy at kan_ch01_stand(960) zorder 3
    with Dissolve(1)
    hide head
    hachiman "(If I had to, I'd want to go for a match with Totsuka. Forget about that, I want to do it anyway. At any cost!)"

    hide saika
    with dissolve
    hachiman "(With that being said, I wonder what they're doing for Valentine's.)"

    scene bg classroom day
    with dissolve
    hachiman "(They're the normies, so I think I might get some idea on what to do for that Valentine's festival.)"

    hachiman "(I'll have Yuigahama discreetly breach the topic.)"

    play sound "audio/sfx/tech/se03_01_message_send.ogg"
    play sound "audio/sfx/tech/se03_308_phone_notification.ogg"
    scene bg classroom day at kan_cam(1.5, 626.7, 246.7)
    show yui school_uniform mid_center happy at kan_ch01_stand(960) zorder 3
    with dissolve
    show head yui school_uniform face_center happy
    voice "audio/voice/01/CMM/07/YUI/yui004.ogg"
    yui "Hm?"

    show yui school_uniform mid_center vhappy
    with dissolve
    show head yui school_uniform face_center vhappy
    voice "audio/voice/01/CMM/07/YUI/yui005.ogg"
    yui "「…………」"

    play sound "audio/sfx/tech/se03_308_phone_notification.ogg"
    hide head
    voice "audio/voice/01/CMM/07/HA/ha001.ogg"
    hachiman "Alright."

    show yui school_uniform mid_right vhappy
    with dissolve
    window hide
    call screen kan_chapter_chat(ch01_common_07_chat, 1)

    call screen kan_chapter_chat(ch01_common_07_chat, 2)
    window auto

    show yui school_uniform mid_left happy
    with dissolve
    show head yui school_uniform face_left happy
    voice "audio/voice/01/CMM/07/YUI/yui006.ogg"
    yui "Hey, so it's gonna be Valentine's soon, right?"

    hide head
    hachiman "(Yuigahama-san? Do you know what nonchalant means? Well, whatever.)"

    scene bg classroom day
    show hayama school_uniform mid_right happy at kan_ch01_stand(552) zorder 3
    show tobe school_uniform mid_center happy at kan_ch01_stand(1368) zorder 2
    with dissolve
    show head hayama school_uniform face_right happy
    voice "audio/voice/01/CMM/07/HY/hy004.ogg"
    hayama "Ah, I guess it's already that season..."

    show tobe school_uniform mid_center sad
    with dissolve
    show head tobe school_uniform face_center sad
    voice "audio/voice/01/CMM/07/TO/to007.ogg"
    tobe "You'll do fine, Hayato-kun, but it'll suck to be me."

    show hayama school_uniform mid_center happy
    with dissolve
    show head hayama school_uniform face_center happy
    voice "audio/voice/01/CMM/07/HY/hy005.ogg"
    hayama "You should do what you can about that. I'm sure you have some admirers."

    show head tobe school_uniform face_center sad
    voice "audio/voice/01/CMM/07/TO/to008.ogg"
    tobe "You think? You don't accept any though, right? It's kind of a waste..."

    show head yumiko school_uniform face_left frown
    voice "audio/voice/01/CMM/07/MIU/mxu006.ogg"
    yumiko "Hm..."

    hide head
    hachiman "(Oh?)"

    "Hayama's probably doing that to avoid any needless trouble."

    "But I don't think the girls that have feelings for him can get behind that."

    scene bg classroom day at kan_cam(1.5, 626.7, 246.7)
    show ebina school_uniform mid_center worried at kan_ch01_stand(552) zorder 3
    show yumiko school_uniform mid_left frown at kan_ch01_stand(1368) zorder 2
    with dissolve
    show head yumiko school_uniform face_left frown
    voice "audio/voice/01/CMM/07/MIU/mxu007.ogg"
    yumiko "「…………」"

    hide head
    "In fact, the girl heading that list, Miura, is looking bored, playing with her hair."

    show head yui school_uniform face_center happy
    voice "audio/voice/01/CMM/07/YUI/yui007.ogg"
    yui "I get how you feel though, Hayato-kun. Getting chocolate from people you don't really know is kind of scary. Yeah."

    show ebina school_uniform mid_center vhappy
    with dissolve
    show head ebina school_uniform face_center vhappy
    voice "audio/voice/01/CMM/07/EB/eb010.ogg"
    ebina "Wait. You don't receive, so... you attack? So Hikitani-kun's on the receiving end?"

    play sound "audio/sfx/random/se10_302_tissue_pull.ogg"
    show yumiko school_uniform mid_center frown
    with dissolve
    show head yumiko school_uniform face_center frown
    voice "audio/voice/01/CMM/07/MIU/mxu008.ogg"
    yumiko "God... Here Ebina, a tissue. Your nose is bleeding."

    show ebina school_uniform mid_center worried
    with dissolve
    show head ebina school_uniform face_center worried
    voice "audio/voice/01/CMM/07/EB/eb011.ogg"
    ebina "T-Thanks. Fuhihi."

    hide head
    hachiman "(How can she say stuff like that with a straight face...?)"

    scene bg classroom day
    show hayama school_uniform mid_center happy at kan_ch01_stand(552) zorder 3
    show tobe school_uniform mid_center happy at kan_ch01_stand(1368) zorder 2
    with dissolve
    show head tobe school_uniform face_center happy
    voice "audio/voice/01/CMM/07/TO/to009.ogg"
    tobe "But I really think it's a waste. You know, as a guy."

    show hayama school_uniform mid_right happy
    with dissolve
    show head hayama school_uniform face_right happy
    voice "audio/voice/01/CMM/07/HY/hy006.ogg"
    hayama "Don't worry about me. More importantly Tobe, you have to put in some effort to get chocolate."

    show tobe school_uniform mid_center sad
    with dissolve
    show head tobe school_uniform face_center sad
    voice "audio/voice/01/CMM/07/TO/to010.ogg"
    tobe "Yeah, that's how it goes."

    show head yui school_uniform face_left happy
    voice "audio/voice/01/CMM/07/YUI/yui008.ogg"
    yui "What kind of chocolate do you wanna get, Tobecchi? Handmade?"

    show tobe school_uniform mid_center vhappy
    with dissolve
    show head tobe school_uniform face_center vhappy
    voice "audio/voice/01/CMM/07/TO/to011.ogg"
    tobe "'Course! Heart-shaped handmade chocolate would make any guy melt!"

    hide head
    hachiman "(What's important in handmade chocolate isn't the shape, but rather the fact it's handmade that gets guys going I think...)"

    hachiman "(I've read about people having had a girl's hair or nail in the chocolate they get...)"

    hachiman "(Ah, we're getting into terrifying rather than exciting territory here...)"

    show tobe school_uniform mid_center sad
    with dissolve
    show head tobe school_uniform face_center sad
    voice "audio/voice/01/CMM/07/TO/to012.ogg"
    tobe "At this point, I don't really care if it's handmade or not, I just want to get something..."

    show hayama school_uniform mid_center frown
    with dissolve
    show head hayama school_uniform face_center frown
    voice "audio/voice/01/CMM/07/HY/hy007.ogg"
    hayama "Tobe, I can't say I agree with that."

    show head ebina school_uniform face_left surprised
    voice "audio/voice/01/CMM/07/EB/eb012.ogg"
    ebina "Acting like store bought chocolate is cheap in any sense is a bit... The girls are always thinking of what will make the guy happy and choose accordingly."

    show tobe school_uniform mid_center vhappy
    with dissolve
    show head tobe school_uniform face_center vhappy
    voice "audio/voice/01/CMM/07/TO/to013.ogg"
    tobe "Right. So true. The feelings are most important."

    show hayama school_uniform mid_center worried
    with dissolve
    show head hayama school_uniform face_center worried
    voice "audio/voice/01/CMM/07/HY/hy008.ogg"
    hayama "That was a quick change of tone..."

    scene bg classroom day at kan_cam(1.5, 626.7, 246.7)
    show yui school_uniform mid_right happy at kan_ch01_stand(552) zorder 3
    show yumiko school_uniform mid_left happy at kan_ch01_stand(1368) zorder 2
    with dissolve
    show head yui school_uniform face_right happy
    voice "audio/voice/01/CMM/07/YUI/yui009.ogg"
    yui "The feelings really are the most important though. Whether it's store bought or not."

    show yumiko school_uniform mid_left frown
    with dissolve
    show head yumiko school_uniform face_left frown
    voice "audio/voice/01/CMM/07/MIU/mxu009.ogg"
    yumiko "...Well, I guess. Girls have to work up the courage too."

    hide head
    hachiman "(Yeah, only when they're giving it to someone they actually care about, right?)"

    hachiman "(Well, I bet Tobe would be happy to receive chocolate from Ebina under any shape or form though.)"

    play sound "audio/sfx/tech/se03_308_phone_notification.ogg"
    scene bg classroom day
    with dissolve
    voice "audio/voice/01/CMM/07/HA/ha002.ogg"
    hachiman "Hm?"

    hachiman "(It's from Yuigahama...)"

    scene bg classroom day at kan_cam(2, 890, 210)
    show yui school_uniform near_right vhappy at kan_ch01_stand(960) zorder 3
    with dissolve
    window hide
    call screen kan_chapter_chat(ch01_common_07_chat, 3)
    window auto

    hachiman "(Sure. I think the whole classroom did.)"

    scene bg classroom day
    with dissolve
    hachiman "(Though I didn't get much besides chocolate talk... I... forgot to ask her to try and extract info that would be actually useful for the festival. Yeah, I totally did.)"

    hachiman "(Well, break is ending real soon, so I guess I'll try thinking by myself again...)"

    hachiman "(Before that... \"Good job.\" ...and send.)"

    play sound "audio/sfx/tech/se03_02_phone_tap.ogg"
    return
