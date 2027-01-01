label ch03_hiratsuka_02_ceremony:
    window auto hide
    play music "audio/bgm/bgm08_morning_comes_over_them_loop.ogg"
    scene bg sky day
    with dissolve
    "The closing ceremony and the farewell ceremony went smoothly."

    "Today marks the day Hiratsuka-sensei leaves Sobu High. I thought for sure I'd let out a waterfall like I did when Meguri-senpai graduated, but I even surprised myself when I didn't."

    "Hiratsuka-sensei led her final homeroom and now it was after school hours."

    scene black
    with Dissolve(0.6)
    pause 1.9
    scene bg clubroom day
    show iroha school_uniform mid_center happy at kan_ch01_stand(960) zorder 3
    with Dissolve(0.6)
    show head iroha school_uniform face_center happy
    $ kan_face_at(2.1, "iroha vhappy")
    voice "audio/voice/03/SIZ/02/IR/ir000.ogg"
    show iroha speaking
    iroha "One more time... Hiratsuka-sensei, thank you for looking after us and thank you for everything!"
    show iroha -speaking

    play sound "audio/sfx/interactions/se01_306_applause.ogg"
    show yui school_uniform mid_center sad at kan_ch01_stand(426) zorder 2
    with dissolve
    show head yui school_uniform face_center sad
    voice "audio/voice/03/SIZ/02/YUI/yui000.ogg"
    yui "Thank you sho much..."

    stop sound
    show iroha school_uniform mid_left sad
    with dissolve
    show head iroha school_uniform face_left sad
    voice "audio/voice/03/SIZ/02/IR/ir001.ogg"
    iroha "Eh... Yui-senpai, I get the sentiment, but aren't you going a bit overboard?"

    show head yui school_uniform face_center sad
    show yui:
        ease 0.8 yoffset 128
    voice "audio/voice/03/SIZ/02/YUI/yui001.ogg"
    yui "But... but... sensei..."

    show head iroha school_uniform face_left sad
    voice "audio/voice/03/SIZ/02/IR/ir002.ogg"
    iroha "She can't even talk at this point. Also, don't you think if you cry this much, you'll make Yukinoshita-senpai, who hasn't shed a single tear, look inhuman?"

    show yukino school_uniform mid_left frown at kan_ch01_stand(1494) zorder 1
    with dissolve
    show head yukino school_uniform face_left frown
    voice "audio/voice/03/SIZ/02/YUK/yuk000.ogg"
    yukino "Seeing Yuigahama-san cry this much makes me fully regain my presence of mind more than anything."

    show yui school_uniform mid_center surprised
    with dissolve
    show head yui school_uniform face_center surprised
    show yui:
        ease 0.4 yoffset 0
    voice "audio/voice/03/SIZ/02/YUI/yui002.ogg"
    yui "That's too real!"

    show iroha school_uniform mid_center worried
    with dissolve
    show head iroha school_uniform face_center worried
    voice "audio/voice/03/SIZ/02/IR/ir003.ogg"
    iroha "{size=-5}Ah, I get that~ You're like one of those people that hold their own waterfall back when they're watching a tearjerker and the person next to them is bawling their eyes out. Honestly, if you want to cry, just a decent amount is fine.{/size}"

    show yui school_uniform mid_right pout
    with dissolve
    show head yui school_uniform face_right pout
    voice "audio/voice/03/SIZ/02/YUI/yui003.ogg"
    yui "You're being super dry too!"

    show yukino school_uniform mid_left vhappy
    with dissolve
    show head yukino school_uniform face_left vhappy
    voice "audio/voice/03/SIZ/02/YUK/yuk001.ogg"
    yukino "In any case, thank you for taking care of us, Hiratsuka-sensei. I hope that you will be able to do what you do now without issue where you're transferring."

    hide iroha
    hide yui
    hide yukino
    show hiratsuka home mid_center happy at kan_ch01_stand(960) zorder 3
    with dissolve
    show head hiratsuka home face_center happy
    voice "audio/voice/03/SIZ/02/SIZ/siz000.ogg"
    hiratsuka "Mhm. I'm honestly not sure how to react to the difference in reception here, but that aside, being seen off like this by my beloved students isn't too bad."

    show head yui school_uniform face_center sad
    voice "audio/voice/03/SIZ/02/YUI/yui004.ogg"
    yui "Sensei... sensei... can you stay just one more year?"

    show hiratsuka home mid_center pout
    with dissolve
    show head hiratsuka home face_center pout
    voice "audio/voice/03/SIZ/02/SIZ/siz001.ogg"
    hiratsuka "Come on now, don't say that like it's possible. And if you cry like that, even though I'm too old for it, I might just do the same."

    voice "audio/voice/03/SIZ/02/SIZ/siz002.ogg"
    hiratsuka "The only thing I really regret is not being able to see you all graduate..."

    show head yukino school_uniform face_center vhappy
    voice "audio/voice/03/SIZ/02/YUK/yuk002.ogg"
    yukino "I regret I won't be able to see Hiratsuka-sensei get married too."

    show hiratsuka home mid_center unimpressed
    with dissolve
    show head hiratsuka home face_center unimpressed
    voice "audio/voice/03/SIZ/02/SIZ/siz003.ogg"
    hiratsuka "Hey, Yukinoshita..."

    show head iroha school_uniform face_right happy
    voice "audio/voice/03/SIZ/02/IR/ir004.ogg"
    iroha "{size=-2}No, no, no, sensei, thi~~-~s is just Yukinoshita-senpai's way of hiding her embarrassment! I've seen it! You know how some people crack jokes because they might cry if they take things too seriously? That's her.{/size}"

    show hiratsuka home mid_left unimpressed
    with dissolve
    show head hiratsuka home face_left unimpressed
    voice "audio/voice/03/SIZ/02/SIZ/siz004.ogg"
    hiratsuka "I see. I guess that's an aspect to consider..."

    hide hiratsuka
    show yui school_uniform mid_center sad at kan_ch01_stand(426) zorder 3
    show iroha school_uniform mid_center happy at kan_ch01_stand(960) zorder 2
    show yukino school_uniform mid_left pout at kan_ch01_stand(1494) zorder 1
    with dissolve
    show head yukino school_uniform face_left pout
    voice "audio/voice/03/SIZ/02/YUK/yuk003.ogg"
    yukino "That's really not what's happening."

    show iroha school_uniform mid_center sad
    with dissolve
    show head iroha school_uniform face_center sad
    voice "audio/voice/03/SIZ/02/IR/ir005.ogg"
    iroha "Say, that aside, there's some guy here that hasn't said a word for some reason..."

    hide head
    voice "audio/voice/03/SIZ/02/HA/ha000.ogg"
    hachiman "Eh? Oh, me?"

    show yui school_uniform mid_center frown
    with dissolve
    show head yui school_uniform face_center frown
    voice "audio/voice/03/SIZ/02/YUI/yui005.ogg"
    yui "That's right, Hikki! Why've you been so quiet!?"

    show iroha school_uniform mid_left sad
    with dissolve
    show head iroha school_uniform face_left sad
    voice "audio/voice/03/SIZ/02/IR/ir006.ogg"
    iroha "Oh, I get what he's doing. He's like one of those hardcore otaku fanboys that sits behind the crying ones and looks on with a hard look at his favorite idol's graduation concert."

    hide head
    voice "audio/voice/03/SIZ/02/HA/ha001.ogg"
    hachiman "What's with that excessively specific metaphor..."

    show yukino school_uniform mid_left frown
    with dissolve
    show head yukino school_uniform face_left frown
    voice "audio/voice/03/SIZ/02/YUK/yuk004.ogg"
    yukino "Hikigaya-kun. I think even a middle schooler can sense that you've honed that kind of reaction."

    hide head
    voice "audio/voice/03/SIZ/02/HA/ha002.ogg"
    hachiman "Hey, this is a move that a lot of men do, so could you stop with the overgeneralized bombarding?"

    voice "audio/voice/03/SIZ/02/HA/ha003.ogg"
    hachiman "Besides, it's not like I'm trying to do that..."

    show head hiratsuka home face_left happy
    voice "audio/voice/03/SIZ/02/SIZ/siz005.ogg"
    hiratsuka "Mhm. We've already said our own goodbyes. There's probably nothing to talk about at this point."

    show yui school_uniform mid_center pout
    with dissolve
    show head yui school_uniform face_center pout
    voice "audio/voice/03/SIZ/02/YUI/yui006.ogg"
    yui "Eh? Really?"

    show head iroha school_uniform face_left sad
    voice "audio/voice/03/SIZ/02/IR/ir007.ogg"
    iroha "That kind of feels like something an overly attached otaku would do too..."

    hide head
    voice "audio/voice/03/SIZ/02/HA/ha004.ogg"
    hachiman "Say, is everything I do something an overly attached otaku would do in your mind, Isshiki? Is everything I do going to look creepy?"

    show iroha school_uniform mid_center happy
    with dissolve
    show head iroha school_uniform face_center happy
    voice "audio/voice/03/SIZ/02/IR/ir008.ogg"
    iroha "Well, never mind that, I want us to talk about Hiratsuka-sensei's farewell party! I've reserved a karaoke room and you're coming too, right, Hiratsuka-sensei!?"

    show head hiratsuka home face_center happy
    voice "audio/voice/03/SIZ/02/SIZ/siz006.ogg"
    hiratsuka "Yeah. I've still got a bit of work to do at the faculty room, so I'll get that done and meet up with you."

    show iroha school_uniform mid_center vhappy
    with dissolve
    show head iroha school_uniform face_center vhappy
    voice "audio/voice/03/SIZ/02/IR/ir009.ogg"
    iroha "Oka~y! So with that said, we should head out~!"

    show yukino school_uniform mid_left vhappy
    with dissolve
    show head yukino school_uniform face_left vhappy
    voice "audio/voice/03/SIZ/02/YUK/yuk005.ogg"
    yukino "Alright."

    show yui school_uniform mid_right vhappy
    with dissolve
    show head yui school_uniform face_right vhappy
    voice "audio/voice/03/SIZ/02/YUI/yui007.ogg"
    yui "Okay~!"

    stop music fadeout 0.4
    play sound "audio/sfx/doors/se04_307_club_door_open.ogg"
    hide yui
    hide iroha
    hide yukino
    with dissolve
    hide head
    "A farewell party to send off Hiratsuka-sensei. Isshiki has had it planned for a few days now."

    "{size=-2}Hiratsuka-sensei'll probably come to the school for a while to clean up paperwork after the farewell ceremony, but since the students are going into a long vacation, this party will be the last time I get to see her.{/size}"

    "That's what I thought yesterday. But now--"

    play music "audio/bgm/bgm19_drifting_apart_helplessly_loop.ogg"
    scene bg clubroom day at kan_cam(1.5, 13.33, 113.3)
    show hiratsuka home mid_left happy at kan_ch01_stand(960) zorder 3
    with dissolve
    voice "audio/voice/03/SIZ/02/HA/ha005.ogg"
    hachiman "Um, sensei."

    show hiratsuka home mid_center annoyed
    with dissolve
    show head hiratsuka home face_center annoyed
    voice "audio/voice/03/SIZ/02/SIZ/siz007.ogg"
    hiratsuka "Hm? What's wrong? Did you leave something in the clubroom?"

    hide head
    voice "audio/voice/03/SIZ/02/HA/ha006.ogg"
    hachiman "No..."

    scene white
    with Dissolve(0.5)
    pause 2.3
    scene bg event_stage day
    show hiratsuka school_uniform mid_left happy at kan_ch01_stand(960) zorder 3
    show flashback zorder 4
    with dissolve
    voice "audio/voice/03/SIZ/02/HA/ha007.ogg"
    hachiman "Goodbye, sensei."

    show hiratsuka school_uniform mid_center happy
    with dissolve
    show head hiratsuka school_uniform face_center happy
    voice "audio/voice/03/SIZ/02/SIZ/siz008.ogg"
    hiratsuka "Yeah, goodbye."

    scene white
    with Dissolve(0.5)
    pause 1.1
    scene bg clubroom day
    with dissolve
    hide head
    "When I said those words, I felt a pain that I hadn't felt before."

    "Understanding a person's mind is difficult. Even understanding your own is. You don't notice feelings you have until you lose whatever is attached to them."

    "You lose it and before you know it, the only thing you'll find in it's place is a hole and an outline of where it used to be."

    "To be completely honest, I don't fully understand what kind of feelings I hold right now. I thought that since I don't understand them, it's fine to just end things on that note."

    "Buds that could've otherwise blossomed ripped out with our goodbyes."

    scene black
    with ImageDissolve(eye_mask, 0.6, 64, reverse=True)
    "That's what I thought parting meant."

    "I told myself that it's something that can't be helped, so I chose the easy way out and gave up. Yesterday that is."

    "But that's not what I'm looking for today. That's not who I am today. The answer I should've chosen is simple."

    play sound "audio/sfx/doors/se04_307_club_door_open.ogg"
    "And it goes like this--"

    return
