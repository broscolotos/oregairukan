label ch03_iroha_01_clubroom:
    play sound "audio/sfx/doors/se04_307_club_door_open.ogg"
    scene black
    with Dissolve(0.5)
    pause 1.1
    scene bg clubroom day
    show komachi sobu_uniform mid_center vhappy at kan_ch01_stand(960) zorder 3
    with Dissolve(0.5)
    show head komachi sobu_uniform face_center vhappy
    voice "audio/voice/03/IR/01/KO/ko000.ogg"
    komachi "Oh, it's you, Onii-chan. You're late."

    hide head
    voice "audio/voice/03/IR/01/HA/ha000.ogg"
    hachiman "Yeah."

    stop sound
    scene bg clubroom day at kan_cam(1.5, 320, 113.3)
    show komachi sobu_uniform near_center happy at kan_ch01_stand(960) zorder 3
    with dissolve
    hachiman "{size=-8}(That's right. Right now, in this room with us, is the reigning, untouchable, peerless, descended from the heavens little sister of the world, Komachi-sama. She's become our president. By the way, doesn't this uniform look too cute on her?){/size}"

    "Komachi took Sobu High's entrance exam and passed with flying colors."

    "From this spring, she'll go to Sobu as the number one student and she's also inheriting the Service Club as the president."

    scene bg clubroom day
    show yui school_uniform mid_center pout at kan_ch01_stand(960) zorder 3
    with dissolve
    show head yui school_uniform face_center pout
    voice "audio/voice/03/IR/01/YUI/yui000.ogg"
    yui "Hikki, why are you paying your respects to Komachi-chan?"

    hide head
    voice "audio/voice/03/IR/01/HA/ha001.ogg"
    hachiman "Are you serious? Just how thankful do you think I am to be talking to Komachi in this room? She's so precious, I can't even talk to her in the hallway when we bump into each other."

    show yui school_uniform mid_center surprised
    with dissolve
    show head yui school_uniform face_center surprised
    voice "audio/voice/03/IR/01/YUI/yui001.ogg"
    yui "There it is! Hikki's siscon-ism!"

    show komachi sobu_uniform mid_left unimpressed at kan_ch01_stand(1494) zorder 2
    with dissolve
    show head komachi sobu_uniform face_left unimpressed
    voice "audio/voice/03/IR/01/KO/ko001.ogg"
    komachi "No, we don't talk because Komachi pretends Onii-chan doesn't exist when she's at school."

    show yui school_uniform mid_center pout
    with dissolve
    hide head
    hachiman "(This revelation came as a shock to Hachiman.)"

    show yukino school_uniform mid_center frown at kan_ch01_stand(426) zorder 1
    with dissolve
    show head yukino school_uniform face_center frown
    voice "audio/voice/03/IR/01/YUK/yuk000.ogg"
    yukino "It can't be helped. If your classmates knew you have an older brother like this, it might affect your new life as a student. It might even influence how the school scores you..."

    show yukino school_uniform mid_center sad
    with dissolve
    show head yukino school_uniform face_center sad
    voice "audio/voice/03/IR/01/YUK/yuk001.ogg"
    yukino "You might even lose out on career opportunities if they run a background check on you... And that's simply because Komachi-san has a brother like this..."

    hide head
    voice "audio/voice/03/IR/01/HA/ha002.ogg"
    hachiman "Can you not make me sound like a criminal?"

    show komachi sobu_uniform mid_center pout
    with dissolve
    show head komachi sobu_uniform face_center pout
    voice "audio/voice/03/IR/01/KO/ko002.ogg"
    komachi "I'm deeply sorry for anything my brother has said that has caused you any discomfort. I will do my best to keep this from ever happening again."

    hide head
    voice "audio/voice/03/IR/01/HA/ha003.ogg"
    hachiman "That sounds exactly like something someone would say if they had a relative that's a criminal..."

    voice "audio/voice/03/IR/01/HA/ha004.ogg"
    hachiman "Say, I'm getting ripped to shreds right now, so could you not at least attempt to back me up? Isshiki-san."

    hide yui
    hide komachi
    hide yukino
    show iroha school_uniform mid_right happy at kan_ch01_stand(960) zorder 3
    with dissolve
    show head iroha school_uniform face_right happy
    $ kan_face_at(4.4, "iroha vhappy")
    voice "audio/voice/03/IR/01/IR/ir000.ogg"
    show iroha speaking
    iroha "Eh? You're far from being ripped to shreds. It's alright senpai, you're tough, so you still have a ways to go. This is the time for enduring. Fight o~n!"
    show iroha -speaking

    hide head
    voice "audio/voice/03/IR/01/HA/ha005.ogg"
    hachiman "No, but really, help me, would you? Shield me? Why are you making me fight still? Are you having fun watching me get verbally battered?"

    show iroha school_uniform mid_right worried
    with dissolve
    show head iroha school_uniform face_right worried
    voice "audio/voice/03/IR/01/IR/ir001.ogg"
    iroha "It's not fun, but..."

    show iroha school_uniform mid_center happy
    with dissolve
    show head iroha school_uniform face_center happy
    voice "audio/voice/03/IR/01/IR/ir002.ogg"
    iroha "It's just that men that are battered and exhausted can be easily won over if you're even a little kind to them. That sounds good to me♪"

    hide head
    voice "audio/voice/03/IR/01/HA/ha006.ogg"
    hachiman "No, it's not good... Your grasp on people is actually terrifying..."

    hide iroha
    show yukino school_uniform mid_right vhappy at kan_ch01_stand(552) zorder 3
    show yui school_uniform mid_center happy at kan_ch01_stand(1368) zorder 2
    with dissolve
    show head yukino school_uniform face_right vhappy
    voice "audio/voice/03/IR/01/YUK/yuk002.ogg"
    yukino "「…………」"

    voice "audio/voice/03/IR/01/YUK/yuk003.ogg"
    yukino "Looks like we should drive Hikigaya-kun into a wall some more for Isshiki-san's sake too."

    hide head
    voice "audio/voice/03/IR/01/HA/ha007.ogg"
    hachiman "Stop it, okay? I'm not going to be just exhausted, I'll break. And I won't be able to hit a restart button."

    show yui school_uniform mid_left happy
    with dissolve
    show head yui school_uniform face_left happy
    voice "audio/voice/03/IR/01/YUI/yui002.ogg"
    yui "Come on, don't bully Hikki too much, everyone."

    hide head
    voice "audio/voice/03/IR/01/HA/ha008.ogg"
    hachiman "Oh, only Yuigahama came to my rescue. Yuigahama really is a good person... Huh? I feel like I'm totally being won over right now. Yikes..."

    show yui school_uniform mid_left surprised
    with dissolve
    show head yui school_uniform face_left surprised
    voice "audio/voice/03/IR/01/YUI/yui003.ogg"
    yui "Eh!? I-I wasn't defending you with that in mind, okay!?"

    scene bg clubroom day at kan_cam(1.5, 320, 113.3)
    show iroha school_uniform near_center vhappy at kan_ch01_stand(960) zorder 3
    with dissolve
    show head iroha school_uniform face_center vhappy
    voice "audio/voice/03/IR/01/IR/ir003.ogg"
    iroha "「…………」"

    scene bg clubroom day
    show iroha school_uniform mid_right happy at kan_ch01_stand(552) zorder 3
    show yui school_uniform mid_left pout at kan_ch01_stand(1368) zorder 2
    with dissolve
    show head iroha school_uniform face_right happy
    voice "audio/voice/03/IR/01/IR/ir004.ogg"
    iroha "Hey, Yui-senpai~? Could you not make passes at my boyfriend right in front of me~?"

    show head yui school_uniform face_left pout
    voice "audio/voice/03/IR/01/YUI/yui004.ogg"
    yui "L-Like I said, that's not what I was trying to do!"

    show iroha school_uniform mid_right vhappy
    with dissolve
    show head iroha school_uniform face_right vhappy
    voice "audio/voice/03/IR/01/IR/ir005.ogg"
    iroha "I don't know about that~"

    hide head
    "My relationship with Isshiki has changed."

    hide iroha
    hide yui
    show yukino school_uniform mid_center vhappy at kan_ch01_stand(552) zorder 3
    show komachi sobu_uniform mid_left vhappy at kan_ch01_stand(1368) zorder 2
    with dissolve
    "Even the relationships and the members of the Service Club changed."

    "But there's also things that haven't changed. For example, the vibe between Yukinoshita, Yuigahama and me. And the happily smiling Isshiki next to us."

    scene black
    with dissolve
    "And that's exactly what me and Isshiki, and surely, Yukinoshita and Yuigahama wanted to protect."

    "Through a lot of twists and turns, we weaved our yearned daily life via changed and unchanged things."

    pause 1.5
    scene bg clubroom day
    show yui school_uniform mid_center happy at kan_ch01_stand(960) zorder 3
    with dissolve
    show head yui school_uniform face_center happy
    voice "audio/voice/03/IR/01/YUI/yui005.ogg"
    yui "By the way, I baked cookies today... Want to try them?"

    show komachi sobu_uniform mid_center vhappy at kan_ch01_stand(1494) zorder 2
    with dissolve
    show head komachi sobu_uniform face_center vhappy
    voice "audio/voice/03/IR/01/KO/ko003.ogg"
    komachi "Handmade by you, Yui-san!? I do!"

    hide head
    voice "audio/voice/03/IR/01/HA/ha009.ogg"
    hachiman "It's better you don't get your hopes up."

    show yui school_uniform mid_center frown
    with dissolve
    show head yui school_uniform face_center frown
    voice "audio/voice/03/IR/01/YUI/yui006.ogg"
    yui "That's so mean, Hikki! I've practiced a lot since then, okay!?"

    show yukino school_uniform mid_right vhappy at kan_ch01_stand(426) zorder 1
    with dissolve
    show head yukino school_uniform face_right vhappy
    voice "audio/voice/03/IR/01/YUK/yuk004.ogg"
    yukino "Then I suppose I'll brew some more tea."

    stop music fadeout 0.5
    scene black
    with Dissolve(0.5)
    pause 2.0
    play music "audio/bgm/bgm41_peaceful_days_are_precious_loop.ogg"
    scene ev clubroom_group a
    with Dissolve(0.5)
    hide head
    voice "audio/voice/03/IR/01/IR/ir006.ogg"
    iroha "Aren't they pretty good?"

    voice "audio/voice/03/IR/01/YUI/yui007.ogg"
    yui "Really? I'm so glad. I don't think they really compare to store-bought ones yet though..."

    voice "audio/voice/03/IR/01/IR/ir007.ogg"
    iroha "They're handmade, so there's no need to compare them to store-bought ones, right? These are a little burned and deformed, but I think they're cuter that way."

    voice "audio/voice/03/IR/01/KO/ko004.ogg"
    komachi "「…………」"

    voice "audio/voice/03/IR/01/IR/ir008.ogg"
    iroha "What's wrong, Rice-chan?"

    voice "audio/voice/03/IR/01/KO/ko005.ogg"
    komachi "What you say and the way you talk just sounds a bit like Onii-chan..."

    voice "audio/voice/03/IR/01/IR/ir009.ogg"
    iroha "What? Yikes, I've caught the senpai bug? Ew."

    voice "audio/voice/03/IR/01/HA/ha010.ogg"
    hachiman "Can you not make it sounds like I'm a common cold you've caught?"

    voice "audio/voice/03/IR/01/YUI/yui008.ogg"
    yui "Hey, what do you think about the cookies, Hikki?"

    voice "audio/voice/03/IR/01/HA/ha011.ogg"
    hachiman "They were good. Um... you really outdid yourself. No, honestly, they were really great."

    voice "audio/voice/03/IR/01/YUI/yui009.ogg"
    yui "R-Really!? Ehehe, I'm so glad~"

    voice "audio/voice/03/IR/01/KO/ko006.ogg"
    komachi "Yes, these are perfect! There's a bunch of flavors, but addressing my brother's sweet tooth and also having a refreshing taste is so high in points!"

    voice "audio/voice/03/IR/01/KO/ko007.ogg"
    komachi "And this tea is so good too! It's not too cold or too hot. Just perfectly managed in temperature to fit mine and my brother's dislike for hot drinks! That's Yukino-san for you."

    voice "audio/voice/03/IR/01/YUK/yuk005.ogg"
    yukino "I'm glad you like it."

    voice "audio/voice/03/IR/01/KO/ko008.ogg"
    komachi "Yes, I indeed like it a lot! I haven't eaten delicious tea and cookies like this ever!"

    voice "audio/voice/03/IR/01/KO/ko009.ogg"
    komachi "And comparing Iroha-senpai with that..."

    voice "audio/voice/03/IR/01/IR/ir010.ogg"
    iroha "Huh? Eh? Uh, did you say something, Rice-chan?"

    voice "audio/voice/03/IR/01/KO/ko010.ogg"
    komachi "Hah, I really would've liked if Yukino-san or Yui-san were Komachi's onee-chan..."

    voice "audio/voice/03/IR/01/IR/ir011.ogg"
    iroha "Oh? What the hell are you talking about? You're not satisfied with me as an onee-chan?"

    voice "audio/voice/03/IR/01/KO/ko011.ogg"
    komachi "I wouldn't say I'm not satisfied. I just thought for sure it would be either Yukino-san or Yui-san that would be my onee-chan."

    voice "audio/voice/03/IR/01/KO/ko012.ogg"
    komachi "And despite that, Komachi unknowingly got an onee-chan from who knows where, so I don't know what to think..."

    voice "audio/voice/03/IR/01/KO/ko013.ogg"
    komachi "{size=-6}Moreover, I didn't think the day would come where that onee-chan would be the same sort of trash as my brother... I thought I'd clean up my brother ASAP, but now Komachi's struggle only doubled... Sob sob sob{/size}"

    voice "audio/voice/03/IR/01/HA/ha012.ogg"
    hachiman "Sorry, Komachi. For adding to your troubles."

    voice "audio/voice/03/IR/01/IR/ir012.ogg"
    iroha "Wait, why are you apologizing!? This is where you're supposed to defend your girlfriend! And you call yourself my boyfriend!? You're the worst!"

    voice "audio/voice/03/IR/01/HA/ha013.ogg"
    hachiman "You didn't defend me before. The boomerang just came back."

    voice "audio/voice/03/IR/01/IR/ir013.ogg"
    iroha "By the way, it's me that doesn't know what to think! I knew senpai had a little sister, but I didn't think she'd be a weirdo brocon!"

    voice "audio/voice/03/IR/01/KO/ko014.ogg"
    komachi "Komachi's not a weirdo! Of course I'd be worried if my brother got caught by a trash woman. Ah, that was high in Komachi points!"

    voice "audio/voice/03/IR/01/IR/ir014.ogg"
    iroha "Excuse me? How? It wasn't high at all. Senpai, are you planning on cutting your familial ties with Rice-chan anytime soon?"

    voice "audio/voice/03/IR/01/HA/ha014.ogg"
    hachiman "Don't be silly..."

    hachiman "(You two are alike in a lot of ways, so get along, please?)"

    scene bg clubroom day
    show komachi sobu_uniform mid_center sad at kan_ch01_stand(960) zorder 3
    with dissolve
    show head komachi sobu_uniform face_center sad
    voice "audio/voice/03/IR/01/KO/ko015.ogg"
    komachi "But can we really just drink tea all day, every day?"

    show head yui school_uniform face_center surprised
    voice "audio/voice/03/IR/01/YUI/yui010.ogg"
    yui "Eh? Why?"

    show komachi sobu_uniform mid_center frown
    with dissolve
    show head komachi sobu_uniform face_center frown
    voice "audio/voice/03/IR/01/KO/ko016.ogg"
    komachi "What do you mean why? This is the Service Club! And yet since Komachi joined, there haven't been any requests!"

    show head iroha school_uniform face_center frown
    voice "audio/voice/03/IR/01/IR/ir015.ogg"
    iroha "「…………」"

    show head yui school_uniform face_center pout
    voice "audio/voice/03/IR/01/YUI/yui011.ogg"
    yui "Ah, about that..."

    show head yukino school_uniform face_center frown
    voice "audio/voice/03/IR/01/YUK/yuk006.ogg"
    yukino "When we don't have any request, there's nothing to really do..."

    hide head
    voice "audio/voice/03/IR/01/HA/ha015.ogg"
    hachiman "We just drink tea and read books usually."

    show komachi sobu_uniform mid_left pout
    with dissolve
    show head komachi sobu_uniform face_left pout
    voice "audio/voice/03/IR/01/KO/ko017.ogg"
    komachi "When I see my brother being all stressed out at home, I thought you had a lot more events or work going on."

    hide head
    voice "audio/voice/03/IR/01/HA/ha016.ogg"
    hachiman "Don't jinx it. Doing nothing is the best thing we can be doing."

    scene bg clubroom day at kan_cam(1.5, 626.7, 113.3)
    show iroha school_uniform mid_left happy at kan_ch01_stand(960) zorder 3
    with dissolve
    show head iroha school_uniform face_left happy
    voice "audio/voice/03/IR/01/IR/ir016.ogg"
    iroha "I see, you want to do an event, Rice-chan?"

    show head komachi sobu_uniform face_center happy
    voice "audio/voice/03/IR/01/KO/ko018.ogg"
    komachi "Of course. I went and joined the Service Club, so I want to experience Service Club activity too."

    show iroha school_uniform mid_left vhappy
    with dissolve
    show head iroha school_uniform face_left vhappy
    voice "audio/voice/03/IR/01/IR/ir017.ogg"
    iroha "I see, I see. I'm relieved to hear you say that."

    show head komachi sobu_uniform face_center surprised
    voice "audio/voice/03/IR/01/KO/ko019.ogg"
    komachi "What?"

    show iroha school_uniform mid_center happy
    with dissolve
    show head iroha school_uniform face_center happy
    voice "audio/voice/03/IR/01/IR/ir018.ogg"
    iroha "So, senpai, it's about time."

    hide head
    voice "audio/voice/03/IR/01/HA/ha017.ogg"
    hachiman "Eh? Uh, about time for what?"

    show iroha school_uniform mid_center vhappy
    with dissolve
    show head iroha school_uniform face_center vhappy
    voice "audio/voice/03/IR/01/IR/ir019.ogg"
    iroha "What do you mean~? We have a meeting with Kaihin High at the community center, remember?"

    hide head
    voice "audio/voice/03/IR/01/HA/ha018.ogg"
    hachiman "Remember? First I'm hearing of that. Can you stop adding remember to things like I've agreed to them? And Kaihin High? I have a bad feeling about this..."

    show iroha school_uniform mid_right happy
    with dissolve
    show head iroha school_uniform face_right happy
    voice "audio/voice/03/IR/01/IR/ir020.ogg"
    iroha "The thing is, Kaihin High offered to do a joint program together. Maybe it'd be like a joint ball game tournament?"

    hide head
    voice "audio/voice/03/IR/01/HA/ha019.ogg"
    hachiman "...Wait, don't tell me..."

    show iroha school_uniform mid_right vhappy
    with dissolve
    show head iroha school_uniform face_right vhappy
    voice "audio/voice/03/IR/01/IR/ir021.ogg"
    iroha "Yes. It sounded interesting, so I said we will definitely consider it. We have a meeting in person now, so won't you come with me, senpai?"

    hide head
    voice "audio/voice/03/IR/01/HA/ha020.ogg"
    hachiman "Uh... Wait. We haven't accepted this as the Service Club yet."

    show iroha school_uniform mid_right happy
    with dissolve
    show head iroha school_uniform face_right happy
    voice "audio/voice/03/IR/01/IR/ir022.ogg"
    iroha "And you say that, senpai, but what does the president say? Rice-chan?"

    scene bg clubroom day
    show komachi sobu_uniform mid_center vhappy at kan_ch01_stand(960) zorder 3
    with dissolve
    show head komachi sobu_uniform face_center vhappy
    voice "audio/voice/03/IR/01/KO/ko020.ogg"
    komachi "I want to do it! I didn't think you'd consider Komachi's feelings and offer her such a big job! Iroha-senpai, can I call you onee-chan?"

    show head iroha school_uniform face_center vhappy
    voice "audio/voice/03/IR/01/IR/ir023.ogg"
    iroha "Haha, such a soldier of fortune this little sister."

    show yukino school_uniform mid_right vhappy at kan_ch01_stand(426) zorder 2
    show yui school_uniform mid_center surprised at kan_ch01_stand(1494) zorder 1
    with dissolve
    show head yukino school_uniform face_right vhappy
    voice "audio/voice/03/IR/01/YUK/yuk007.ogg"
    yukino "Well, if the president says so, it can't be helped."

    show yui school_uniform mid_center pout
    with dissolve
    show head yui school_uniform face_center pout
    voice "audio/voice/03/IR/01/YUI/yui012.ogg"
    yui "I feel like Iroha-chan's doing bigger and bigger things."

    scene bg clubroom day at kan_cam(1.5, 626.7, 113.3)
    show iroha school_uniform mid_left happy at kan_ch01_stand(960) zorder 3
    with dissolve
    show head iroha school_uniform face_left happy
    voice "audio/voice/03/IR/01/IR/ir024.ogg"
    iroha "What will you do, senpai? I'll gladly welcome just your help. It's not like I need it to be the Service Club helping me."

    hide head
    voice "audio/voice/03/IR/01/HA/ha021.ogg"
    hachiman "What will I do? I feel like I have only two options, and both of them include me helping."

    show iroha school_uniform mid_left vhappy
    with dissolve
    show head iroha school_uniform face_left vhappy
    voice "audio/voice/03/IR/01/IR/ir025.ogg"
    iroha "That's right! It's only natural, isn't it?"

    show iroha school_uniform mid_center happy
    with dissolve
    show head iroha school_uniform face_center happy
    voice "audio/voice/03/IR/01/IR/ir026.ogg"
    iroha "I mean, it's you who said we'd always be together."

    hide head
    voice "audio/voice/03/IR/01/HA/ha022.ogg"
    hachiman "Eh? Ah, wait, you--!"

    show head yui school_uniform face_center unimpressed
    voice "audio/voice/03/IR/01/YUI/yui013.ogg"
    yui "...Interesting."

    show head yukino school_uniform face_center sly
    voice "audio/voice/03/IR/01/YUK/yuk008.ogg"
    yukino "I think Hikigaya-kun by himself would be more than enough actually."

    hide head
    voice "audio/voice/03/IR/01/HA/ha023.ogg"
    hachiman "I-I get it, alright? Come on, let's go, Isshiki!"

    show iroha school_uniform mid_center vhappy
    with dissolve
    show head iroha school_uniform face_center vhappy
    voice "audio/voice/03/IR/01/IR/ir027.ogg"
    iroha "Okay! I'll go get my bag from the student council room, so let's meet in front of the school."

    show head komachi sobu_uniform face_center happy
    voice "audio/voice/03/IR/01/KO/ko021.ogg"
    komachi "Oh, if it's a meeting, then Komachi, as the president, should..."

    show iroha school_uniform mid_left frown
    with dissolve
    show head iroha school_uniform face_left frown
    voice "audio/voice/03/IR/01/IR/ir028.ogg"
    iroha "It'll be fine if you're not there, Rice-chan. Take a hint, numbnuts."

    show head komachi sobu_uniform face_center surprised
    voice "audio/voice/03/IR/01/KO/ko022.ogg"
    komachi "Uh."

    show iroha school_uniform mid_left vhappy
    with dissolve
    show head iroha school_uniform face_left vhappy
    voice "audio/voice/03/IR/01/IR/ir029.ogg"
    iroha "Come on, senpai, I'm going!"

    hide head
    voice "audio/voice/03/IR/01/HA/ha024.ogg"
    hachiman "Alright, alright..."

    play sound "audio/sfx/doors/se04_307_club_door_open.ogg"
    scene bg clubroom day
    show yukino school_uniform mid_right pout at kan_ch01_stand(426) zorder 3
    show komachi sobu_uniform mid_center surprised at kan_ch01_stand(960) zorder 2
    show yui school_uniform mid_center pout at kan_ch01_stand(1494) zorder 1
    with dissolve
    show head yui school_uniform face_center pout
    voice "audio/voice/03/IR/01/YUI/yui014.ogg"
    yui "They're gone..."

    show yukino school_uniform mid_right frown
    with dissolve
    show head yukino school_uniform face_right frown
    voice "audio/voice/03/IR/01/YUK/yuk009.ogg"
    yukino "Always in a hurry, those two..."

    stop sound
    show komachi sobu_uniform mid_center sad
    with dissolve
    show head komachi sobu_uniform face_center sad
    voice "audio/voice/03/IR/01/KO/ko023.ogg"
    komachi "And Komachi's the president too... I don't think it's right that Iroha-senpai can just decide on her own like that!"

    show yukino school_uniform mid_center vhappy
    with dissolve
    show head yukino school_uniform face_center vhappy
    voice "audio/voice/03/IR/01/YUK/yuk010.ogg"
    yukino "You'd be better off getting used to it. She's just like that."

    show komachi sobu_uniform mid_center pout
    with dissolve
    show head komachi sobu_uniform face_center pout
    voice "audio/voice/03/IR/01/KO/ko024.ogg"
    komachi "Eh..."

    show komachi sobu_uniform mid_center unimpressed
    with dissolve
    show head komachi sobu_uniform face_center unimpressed
    voice "audio/voice/03/IR/01/KO/ko025.ogg"
    komachi "Say, aren't you two a bit too relaxed?"

    show yui school_uniform mid_left pout
    with dissolve
    show head yui school_uniform face_left pout
    voice "audio/voice/03/IR/01/YUI/yui015.ogg"
    yui "Relaxed?"

    show head komachi sobu_uniform face_center unimpressed
    voice "audio/voice/03/IR/01/KO/ko026.ogg"
    komachi "No, it's just that my brother is joined at the hip to Iroha-senpai and you two seem awfully chill about it, I guess."

    show head yui school_uniform face_left pout
    voice "audio/voice/03/IR/01/YUI/yui016.ogg"
    yui "Oh..."

    show yukino school_uniform mid_center pout
    with dissolve
    show head yukino school_uniform face_center pout
    voice "audio/voice/03/IR/01/YUK/yuk011.ogg"
    yukino "...You say some silly things, Komachi-san."

    voice "audio/voice/03/IR/01/YUK/yuk012.ogg"
    yukino "Just who Hikigaya-kun decides to associate with has nothing to do with me. If they're having fun, I can do nothing but watch over them from the side."

    show komachi sobu_uniform mid_center sad
    with dissolve
    show head komachi sobu_uniform face_center sad
    voice "audio/voice/03/IR/01/KO/ko027.ogg"
    komachi "Oh. Well..."

    show yukino school_uniform mid_center unimpressed
    with dissolve
    show head yukino school_uniform face_center unimpressed
    voice "audio/voice/03/IR/01/YUK/yuk013.ogg"
    yukino "...Besides."

    show head komachi sobu_uniform face_center sad
    voice "audio/voice/03/IR/01/KO/ko028.ogg"
    komachi "「？」"

    show yukino school_uniform mid_right vhappy
    with dissolve
    show head yukino school_uniform face_right vhappy
    voice "audio/voice/03/IR/01/YUK/yuk014.ogg"
    yukino "\"The future\" is a long thing."

    show komachi sobu_uniform mid_center surprised
    with dissolve
    show head komachi sobu_uniform face_center surprised
    voice "audio/voice/03/IR/01/KO/ko029.ogg"
    komachi "...Oh!"

    show yui school_uniform mid_left vhappy
    with dissolve
    show head yui school_uniform face_left vhappy
    voice "audio/voice/03/IR/01/YUI/yui017.ogg"
    yui "Fufu."

    show yui school_uniform mid_center happy
    with dissolve
    show head yui school_uniform face_center happy
    voice "audio/voice/03/IR/01/YUI/yui018.ogg"
    yui "Well, there's that, but the point is, we love both Hikki and Iroha-chan. I don't think that will change."

    show head komachi sobu_uniform face_center surprised
    $ kan_face_at(1.5, "komachi vhappy")
    voice "audio/voice/03/IR/01/KO/ko030.ogg"
    show komachi speaking
    komachi "...You two are wonderful! This is exactly why you're Komachi's official onee-chans!"
    show komachi -speaking

    show komachi sobu_uniform mid_left vhappy
    with dissolve
    show head komachi sobu_uniform face_left vhappy
    voice "audio/voice/03/IR/01/KO/ko031.ogg"
    komachi "That's exactly right! If you look at the bigger picture, this is but a speck of time in the end! It's too early to pull back! Let's keep an eagle eye out for the perfect chance and get our hands on the prize!"

    show yukino school_uniform mid_right frown
    with dissolve
    show head yukino school_uniform face_right frown
    voice "audio/voice/03/IR/01/YUK/yuk015.ogg"
    yukino "What are you talking about, I wonder?"

    show yukino school_uniform mid_center pout
    with dissolve
    show head yukino school_uniform face_center pout
    voice "audio/voice/03/IR/01/YUK/yuk016.ogg"
    yukino "More importantly, we should get to work. Let's hurry on and collect information and material on the previous ball game tournaments."

    show yui school_uniform mid_right happy
    with dissolve
    show head yui school_uniform face_right happy
    voice "audio/voice/03/IR/01/YUI/yui019.ogg"
    yui "Oh, Hayato-kun should know about those tournaments! I'll go ask!"

    show komachi sobu_uniform mid_center happy
    with dissolve
    show head komachi sobu_uniform face_center happy
    voice "audio/voice/03/IR/01/KO/ko032.ogg"
    komachi "...That's a relief. Everyone will be the same as usual from now on..."

    show komachi sobu_uniform mid_center vhappy
    with dissolve
    show head komachi sobu_uniform face_center vhappy
    voice "audio/voice/03/IR/01/KO/ko033.ogg"
    komachi "Then Komachi's happy too!"

    hide head
    stop music fadeout 1.0
    scene black
    with Dissolve(0.5)
    pause 1.5
    return
