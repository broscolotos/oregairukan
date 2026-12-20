# Service Club room, after the marathon, up to the club news.
label ch00_common_01_clubroom:
    stop music fadeout 1.5
    scene bg clubroom day with Fade(1.0, 2.3, 1.7)
    "A few days have passed since the marathon event happened under the unforgiving wintry sky."
    "With the \"Find out what path Hayama is taking\" request done, a peaceful atmosphere enveloped the service club."

    window auto hide dissolve
    play music "audio/bgm/bgm61_whoever_has_fun_wins_loop.ogg"
    pause 1.0
    show yukino school_uniform mid_right pout with dissolve
    show head yukino school_uniform face_right pout
    voice "audio/voice/00/CMM/01/YUK/yuk000.ogg"
    yukino "Hikigaya-kun, would you like some more tea?"

    hide head
    voice "audio/voice/00/CMM/01/HA/ha012.ogg"
    hachiman "Mhm, yeah, thanks. Can you do that?"

    show head yukino school_uniform face_right pout
    voice "audio/voice/00/CMM/01/YUK/yuk001.ogg"
    yukino "Yes."

    window auto hide dissolve
    hide yukino with dissolve
    play sound "audio/sfx/interactions/se01_22_tea_pour.ogg"
    pause 3.4
    show yukino school_uniform mid_center pout with dissolve
    pause 0.7
    play sound "audio/sfx/interactions/se01_21_cup_set_down.ogg"
    pause 0.8
    show head yukino school_uniform face_center pout
    voice "audio/voice/00/CMM/01/YUK/yuk002.ogg"
    yukino "Here you are."

    hide head
    voice "audio/voice/00/CMM/01/HA/ha013.ogg"
    hachiman "Thank you."

    scene ev clubroom_tea a with Dissolve(time=1) 
    voice "audio/voice/00/CMM/01/YUI/yui000.ogg"
    yui "So they opened a new cafe at the station, right?"
    voice "audio/voice/00/CMM/01/IR/ir000.ogg"
    iroha "Ah, I know about that one! The interior is sooo fancy!"
    voice "audio/voice/00/CMM/01/YUI/yui001.ogg"
    yui "I know, right? I looked at the menu and it had like, tea cups and tea leaves? You can buy that sort of thing. Iroha-chan, let's go check it out together!"
    voice "audio/voice/00/CMM/01/IR/ir001.ogg"
    iroha "Sure!"
    voice "audio/voice/00/CMM/01/YUI/yui002.ogg"
    yui "You too, Yukinon!"
    voice "audio/voice/00/CMM/01/YUK/yuk003.ogg"
    yukino "Right. I wanted to buy some tea leaves for the club room too."

    scene bg clubroom day at kan_cam(1.5, 13, 114)
    show yui school_uniform mid_center vhappy
    with dissolve
    show head yui school_uniform face_center vhappy
    voice "audio/voice/00/CMM/01/YUI/yui003.ogg"
    yui "And you too, Hikki!"

    hide head
    voice "audio/voice/00/CMM/01/HA/ha014.ogg"
    hachiman "I'll consider it and go if I can."

    show head yui school_uniform face_center frown
    show yui mid_center frown with dissolve
    voice "audio/voice/00/CMM/01/YUI/yui004.ogg"
    yui "That's what somebody who definitely won't go would say!"

    show head iroha school_uniform face_center annoyed
    voice "audio/voice/00/CMM/01/IR/ir002.ogg"
    iroha "This guy's such a drag. Couldn't you have just said \"Alright, I'll go~\"? You could've just been politically correct. It's not like we were actually inviting you anyway."

    show head yui school_uniform face_right pout
    show yui mid_right pout with dissolve
    voice "audio/voice/00/CMM/01/YUI/yui005.ogg"
    yui "But I am actually inviting him!?"

    scene ev clubroom_tea a with dissolve
    hide head
    voice "audio/voice/00/CMM/01/IR/ir003.ogg"
    iroha "I'm just asking him to please read the room.\n\n{i}T/N: It's \"reading the air\" in japanese.{/i}"
    voice "audio/voice/00/CMM/01/YUK/yuk004.ogg"
    yukino "Expecting that of Hikigaya-kun is pointless. He thinks of air as just something to breath in and out. Recent air conditioners have a better grasp of the atmosphere."
    voice "audio/voice/00/CMM/01/YUI/yui006.ogg"
    yui "That's too harsh!"
    voice "audio/voice/00/CMM/01/HA/ha015.ogg"
    hachiman "Recent A.C.s have AI that regulate air temperature. They might actually be better than me at reading the air."
    voice "audio/voice/00/CMM/01/YUI/yui007.ogg"
    yui "And he's so unfazed!!"

    scene ev clubroom_tea b with dissolve
    voice "audio/voice/00/CMM/01/IR/ir004.ogg"
    iroha "There's actually people who can't read the room as much as an A.C. can. It's guys who turn down the A.C. as low as it goes during summer while girls wear scarfs and go for the \"It's cold, turn the A.C. up\" appeal."
    voice "audio/voice/00/CMM/01/HA/ha016.ogg"
    hachiman "I know, right? I mean me and Komachi get in a lot of fights because of that."
    voice "audio/voice/00/CMM/01/IR/ir005.ogg"
    iroha "Komachi? What's that? Some sort of rice?"
    voice "audio/voice/00/CMM/01/HA/ha017.ogg"
    hachiman "It's not rice."
    voice "audio/voice/00/CMM/01/YUI/yui008.ogg"
    yui "Ah, Komachi-chan's Hikki's little sister."

    scene ev clubroom_tea a with dissolve
    voice "audio/voice/00/CMM/01/YUK/yuk005.ogg"
    yukino "If all goes right, she should be our kouhai next year."
    voice "audio/voice/00/CMM/01/IR/ir006.ogg"
    iroha "Huh, is that so? Senpai's little sister, huh... Sounds rough."
    voice "audio/voice/00/CMM/01/HA/ha018.ogg"
    hachiman "Yeah, true. She's taking exams and she's at a difficult age..."
    voice "audio/voice/00/CMM/01/IR/ir007.ogg"
    iroha "No, I was referring to having to live with you, senpai..."
    voice "audio/voice/00/CMM/01/HA/ha019.ogg"
    hachiman "Woah, you came at me from an angle I wasn't expecting. You made it sound natural, too."
    voice "audio/voice/00/CMM/01/YUK/yuk006.ogg"
    yukino "I see... Right, when it comes to living together..."
    voice "audio/voice/00/CMM/01/YUI/yui009.ogg"
    yui "Ah... Yeah..."
    voice "audio/voice/00/CMM/01/IR/ir008.ogg"
    iroha "Right!? With someone who's so like that and can't read the room, too..."
    voice "audio/voice/00/CMM/01/HA/ha020.ogg"
    hachiman "Hold on, hold on. You're wrong, I can read the room. I did just now too."

    scene ev clubroom_tea b with dissolve
    voice "audio/voice/00/CMM/01/IR/ir009.ogg"
    iroha "Eh~? Did you now~?"
    voice "audio/voice/00/CMM/01/HA/ha021.ogg"
    hachiman "Isn't that café super fancy? Isn't it better if I didn't go? The atmosphere there is important, no?"
    voice "audio/voice/00/CMM/01/IR/ir010.ogg"
    iroha "Oh, wow. He actually can get a hint."
    voice "audio/voice/00/CMM/01/HA/ha022.ogg"
    hachiman "Told you."
    voice "audio/voice/00/CMM/01/YUI/yui010.ogg"
    yui "How do you sound proud when you say that!? I don't really think it would ruin the vibe if Hikki comes..."

    scene ev clubroom_tea a with dissolve
    voice "audio/voice/00/CMM/01/YUK/yuk007.ogg"
    yukino "She's right. Nobody cares about you."
    voice "audio/voice/00/CMM/01/HA/ha023.ogg"
    hachiman "There was some grudge in that... But I see. I guess nobody would be bothered if I'm there."
    voice "audio/voice/00/CMM/01/YUK/yuk008.ogg"
    yukino "Yes. I'm sure you'll be left alone, nobody will tell you \"Welcome\" and nobody would take your order."
    voice "audio/voice/00/CMM/01/HA/ha024.ogg"
    hachiman "Even the café's denying my existence now..."
    voice "audio/voice/00/CMM/01/HA/ha025.ogg"
    hachiman "I mean I don't mind. I'm more the stay at home under the kotatsu and sip washed tea type of guy. You're by far more suited to be in a fancy café."

    scene ev clubroom_tea a at kan_cam(1.5, 547, 47) with dissolve
    voice "audio/voice/00/CMM/01/YUI/yui011.ogg"
    yui "Ahaha... I can't say I don't get that though. Once you get under the kotatsu, there's almost no getting out. It's so cozy."
    voice "audio/voice/00/CMM/01/IR/ir011.ogg"
    iroha "True. Chilling and playing with my phone sounds good to me~"
    voice "audio/voice/00/CMM/01/HA/ha026.ogg"
    hachiman "Right? Kotatsu is the best. If we're talking the winter season, as soon as they open kotatsu cafés, the fancy ones will go out of business."
    voice "audio/voice/00/CMM/01/YUK/yuk009.ogg"
    yukino "Again with the absurdities..."
    voice "audio/voice/00/CMM/01/HA/ha027.ogg"
    hachiman "I don't think you can definitively call it absurd. There's other points to support the kotatsu's greatness."
    voice "audio/voice/00/CMM/01/YUI/yui012.ogg"
    yui "Like what?"
    voice "audio/voice/00/CMM/01/HA/ha028.ogg"
    hachiman "Cats also like kotatsus."

    scene ev clubroom_tea a with dissolve
    voice "audio/voice/00/CMM/01/YUK/yuk010.ogg"
    yukino "It's the best."
    voice "audio/voice/00/CMM/01/YUI/yui013.ogg"
    yui "She's completely won over!?"
    voice "audio/voice/00/CMM/01/YUK/yuk011.ogg"
    yukino "You could pet them with your feet and you could also give them the appreciation they deserve on your lap... Fufu."
    hachiman "(Yukinoshita loves cats. It's her only weakness.)"
    voice "audio/voice/00/CMM/01/IR/ir012.ogg"
    iroha "A kotatsu's fine too, but you have to get the fancy cafés down. We'd be lost when push comes to shove otherwise."
    voice "audio/voice/00/CMM/01/YUI/yui014.ogg"
    yui "Right! That'd suck."

    scene ev clubroom_tea b with dissolve
    voice "audio/voice/00/CMM/01/HA/ha030.ogg"
    hachiman "I don't think it would. I think when it comes to natural disaster, the only thing the cafés need to get down is somewhere to evacuate and a means to contact--"
    voice "audio/voice/00/CMM/01/YUI/yui015.ogg"
    yui "Yeah, I don't think that's the \"push comes to shove\" she was talking about."
    voice "audio/voice/00/CMM/01/IR/ir013.ogg"
    iroha "Hah... there you go. The fucking pretending like you're oblivious. You're really {i}that{/i}, senpai. How do I say this? A good-for-nothing?"
    voice "audio/voice/00/CMM/01/HA/ha031.ogg"
    hachiman "A good-for-nothing? I can't entirely deny that. I'm the type of person that wants to be cared for anyway. I actually take that as a compliment."

    scene ev clubroom_tea a with dissolve
    voice "audio/voice/00/CMM/01/YUK/yuk012.ogg"
    yukino "Did you hear that, Isshiki-san? Do go ahead and praise garbage, trash and Hikigaya-kun some more."
    voice "audio/voice/00/CMM/01/HA/ha032.ogg"
    hachiman "Can you not treat people's names as bad words?"

    scene bg clubroom day
    show iroha school_uniform mid_left sad
    with dissolve
    show head iroha school_uniform face_left sad
    voice "audio/voice/00/CMM/01/IR/ir014.ogg"
    iroha "Well, it's senpai we're talking about..."
    hide head
    hachiman "(That sounded like \"Senpai DEATH shine(die)! She has me dying two times over?)"

    show head iroha school_uniform face_center sad
    show iroha mid_center sad with dissolve
    voice "audio/voice/00/CMM/01/IR/ir015.ogg"
    iroha "At the marathon event earlier, you were almost in last place, came back tattered and dirty..."

    hide head
    voice "audio/voice/00/CMM/01/HA/ha034.ogg"
    hachiman "I mean, I had the Hayama thing to take care of."

    show head iroha school_uniform face_center happy
    show iroha mid_center happy with dissolve
    voice "audio/voice/00/CMM/01/IR/ir016.ogg"
    iroha "I was rooting for you, you know?"

    hide head
    voice "audio/voice/00/CMM/01/HA/ha035.ogg"
    hachiman "Yeah, just because Hayama happened to be there..."

    show head iroha school_uniform face_left worried
    show iroha mid_left worried with dissolve
    voice "audio/voice/00/CMM/01/IR/ir017.ogg"
    iroha "Well, that's true, but... I was actually rooting for you. So... I wanted you to look a bit cooler than that."

    hide head
    voice "audio/voice/00/CMM/01/HA/ha036.ogg"
    hachiman "R-Right... Sorry, I guess?"

    scene ev clubroom_tea b with dissolve
    voice "audio/voice/00/CMM/01/YUI/yui016.ogg"
    yui "I thought he looked pretty cool..."
    voice "audio/voice/00/CMM/01/HA/ha037.ogg"
    hachiman "Eh?"
    voice "audio/voice/00/CMM/01/YUI/yui017.ogg"
    yui "Ah! Like... you know!? Looking like you gave it your all type of cool! Tattered and battered... That's so like Hikki, right!?"
    voice "audio/voice/00/CMM/01/HA/ha038.ogg"
    hachiman "That's news to me..."

    scene ev clubroom_tea a with dissolve
    voice "audio/voice/00/CMM/01/YUK/yuk013.ogg"
    yukino "With him being that much in shambles it overshadowed his dead eyes and that tinge of shabbiness he usually has."
    voice "audio/voice/00/CMM/01/HA/ha039.ogg"
    hachiman "You two really didn't give Isshiki the follow-up..."
    voice "audio/voice/00/CMM/01/YUK/yuk014.ogg"
    yukino "But no matter how dirty or uncouth, he somehow made it work in the end... I suppose I'd say he looked cool."
    voice "audio/voice/00/CMM/01/HA/ha040.ogg"
    hachiman "R-Right..."
    voice "audio/voice/00/CMM/01/YUK/yuk015.ogg"
    yukino "So, um... Good work."
    voice "audio/voice/00/CMM/01/HA/ha041.ogg"
    hachiman "...Thanks."
    voice "audio/voice/00/CMM/01/IR/ir018.ogg"
    iroha "Eh? What's with this flow? Now I look petty."
    voice "audio/voice/00/CMM/01/YUK/yuk016.ogg"
    yukino "Oh, not at all. You said Hikigaya-kun was tattered and dirty... I think that was a superb observation."
    voice "audio/voice/00/CMM/01/HA/ha042.ogg"
    hachiman "It wasn't superb at all... Well, even though it was an afterthought, I was thankful you were cheering for me."

    scene bg clubroom day
    show iroha school_uniform mid_right surprised
    with dissolve
    show head iroha school_uniform face_right surprised
    voice "audio/voice/00/CMM/01/IR/ir019.ogg"
    iroha "Eh?"

    hide head
    voice "audio/voice/00/CMM/01/HA/ha043.ogg"
    hachiman "If you ever cheer for me again, I'll try my best to look cool."

    show head iroha school_uniform face_right annoyed
    show iroha mid_right annoyed with dissolve
    voice "audio/voice/00/CMM/01/IR/ir020.ogg"
    iroha "T-That's good! I don't think you'll do it either way though, senpai!"

    hide head
    voice "audio/voice/00/CMM/01/HA/ha044.ogg"
    hachiman "You know me too well."

    show head iroha school_uniform face_right happy
    show iroha mid_right happy with dissolve
    voice "audio/voice/00/CMM/01/IR/ir021.ogg"
    iroha "That might be for the best though. If you tried to look cool, you'd probably fail miserably and it'd be super awkward, senpai."

    hide head
    voice "audio/voice/00/CMM/01/HA/ha045.ogg"
    hachiman "You know me too well..."

    show head iroha school_uniform face_center happy
    show iroha mid_center happy with dissolve
    voice "audio/voice/00/CMM/01/IR/ir022.ogg"
    iroha "I'll be cheering with zero expectations for next time."

    hide head
    voice "audio/voice/00/CMM/01/HA/ha046.ogg"
    hachiman "Yeah, you do that."

    stop music fadeout 1.0
    pause 2.0
    scene bg clubroom day at kan_cam(2.0, 350, 180)
    show iroha school_uniform near_center happy
    with Dissolve(1.0)
    voice "audio/voice/00/CMM/01/HA/ha047.ogg"
    hachiman "By the way, Isshiki-san... Why are you here?"

    play music "audio/bgm/bgm41_peaceful_days_are_precious_loop.ogg"
    show iroha near_center surprised with dissolve
    show head iroha school_uniform face_center surprised
    voice "audio/voice/00/CMM/01/IR/ir023.ogg"
    iroha "Eh, you just noticed?"

    hide head
    voice "audio/voice/00/CMM/01/HA/ha048.ogg"
    hachiman "Well, I'm guessing the student council is bored out of their minds and that's why."

    show head iroha school_uniform face_center worried
    show iroha near_center worried with dissolve
    voice "audio/voice/00/CMM/01/IR/ir024.ogg"
    iroha "There's that too, but... It's not just that. I actually have something I wanted to talk to all of you about..."

    scene bg clubroom day
    show iroha school_uniform mid_center worried at kan_left3
    show yui school_uniform mid_center happy
    show yukino school_uniform mid_left pout at kan_right3
    with dissolve
    show head yukino school_uniform face_left pout
    voice "audio/voice/00/CMM/01/YUK/yuk017.ogg"
    yukino "Another request?"

    show head iroha school_uniform face_left sad
    show iroha mid_left sad at kan_left3 with dissolve
    voice "audio/voice/00/CMM/01/IR/ir025.ogg"
    iroha "No, it's not a request per say..."

    show head yui school_uniform face_center vhappy
    show yui mid_center vhappy with dissolve
    voice "audio/voice/00/CMM/01/YUI/yui018.ogg"
    yui "Oh, is it something that you'd be more comfortable talking about if it was just us girls? Hikki, can you disappear for a bit?"

    hide head
    voice "audio/voice/00/CMM/01/HA/ha049.ogg"
    hachiman "The way you said that... Terrifying..."

    show head iroha school_uniform face_left worried
    show iroha mid_left worried at kan_left3 with dissolve
    voice "audio/voice/00/CMM/01/IR/ir026.ogg"
    iroha "Oh, no, it's something senpai has to hear as well. It's just a bit..."

    hide head
    voice "audio/voice/00/CMM/01/HA/ha050.ogg"
    hachiman "Isshiki."
    voice "audio/voice/00/CMM/01/HA/ha051.ogg"
    hachiman "I hate troublesome things. I really do. Stop putting on airs and tell us. We'll listen."

    show head iroha school_uniform face_center sad
    show iroha mid_center sad at kan_left3 with dissolve
    voice "audio/voice/00/CMM/01/IR/ir027.ogg"
    iroha "Okay, I understand. I'll tell you."

    stop music fadeout 1.0
    pause 1.3
    scene bg clubroom day at kan_cam(2.0, 350, 180)
    show iroha school_uniform near_center worried
    with Dissolve(1.0)
    show head iroha school_uniform face_center worried
    voice "audio/voice/00/CMM/01/IR/ir028.ogg"
    iroha "It seems like the service club will disappear."

    play music "audio/bgm/bgm64_escaping_reality_loop.ogg"
    hide head
    voice "audio/voice/00/CMM/01/HA/ha052.ogg"
    hachiman "...Huh?"

    scene bg clubroom day at kan_cam(1.5, 13, 115)
    show yui school_uniform mid_right pout at kan_left2
    show yukino school_uniform mid_left frown at kan_right2
    with dissolve
    show head yukino school_uniform face_left frown
    voice "audio/voice/00/CMM/01/YUK/yuk018.ogg"
    yukino "Eh?"

    show head yui school_uniform face_right surprised
    show yui mid_right surprised at kan_left2 with dissolve
    voice "audio/voice/00/CMM/01/YUI/yui019.ogg"
    yui "Eh!?"

    window auto hide dissolve
    scene bg sky day with dissolve
    pause 1
    scene black with fade
    $renpy.movie_cutscene("movies/movie_op.webm")

    return
