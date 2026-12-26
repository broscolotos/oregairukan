label ch03_common_01_karaoke:
    stop music fadeout 0.4
    play sound "audio/sfx/doors/se04_303_shop_door_chime.ogg"
    scene ev karaoke_party a
    with Fade(0.5, 3.0, 0.5)
    hide head
    play music "audio/bgm/bgm34_celebrate_this_success_loop.ogg"
    voice "audio/voice/03/CMM/01/SIZ/siz004.ogg"
    hiratsuka "Does everybody have a drink?"

    voice "audio/voice/03/CMM/01/YUI/yui008.ogg"
    yui "We do~!"

    voice "audio/voice/03/CMM/01/IR/ir006.ogg"
    iroha "We're good!"

    voice "audio/voice/03/CMM/01/SIZ/siz005.ogg"
    hiratsuka "Alright. Now, for the toast... Hikigaya!"

    voice "audio/voice/03/CMM/01/HA/ha011.ogg"
    hachiman "Eh?"

    voice "audio/voice/03/CMM/01/SIZ/siz006.ogg"
    hiratsuka "Nobody except you can take the lead on this."

    voice "audio/voice/03/CMM/01/HA/ha012.ogg"
    hachiman "I'm bad at these speeches... Can't Yukinoshita do it?"

    voice "audio/voice/03/CMM/01/YUK/yuk004.ogg"
    yukino "Oh? And can you remind me just who volunteered first when the Valentine's request came in?"

    voice "audio/voice/03/CMM/01/HA/ha013.ogg"
    hachiman "I mean, it's true that I might have gotten the ball rolling, but..."

    voice "audio/voice/03/CMM/01/IR/ir007.ogg"
    iroha "Why don't you do it, senpai? You were the representative of the service club when we went to the conference too."

    voice "audio/voice/03/CMM/01/HA/ha014.ogg"
    hachiman "If we're going with that, wouldn't you be the perfect fit, Isshiki? I mean, with you being the student council president and all..."

    voice "audio/voice/03/CMM/01/YUI/yui009.ogg"
    yui "Um... It was the service club's problem this time around though. I think it'd be better if we did it."

    voice "audio/voice/03/CMM/01/IR/ir008.ogg"
    iroha "Yui-senpai is right!"

    voice "audio/voice/03/CMM/01/SAK/sak003.ogg"
    saki "Say, can you just hurry up?"

    voice "audio/voice/03/CMM/01/ZA/za006.ogg"
    zaimokuza "Right! You don't know when to give up, Hikigaya Hachiman! Hurry up and let me drink my cola!"

    voice "audio/voice/03/CMM/01/SAI/sai004.ogg"
    saika "Do your best, Hachiman!"

    voice "audio/voice/03/CMM/01/HA/ha015.ogg"
    hachiman "Eh..."

    voice "audio/voice/03/CMM/01/YUI/yui010.ogg"
    yui "Hikki, here."

    voice "audio/voice/03/CMM/01/HA/ha016.ogg"
    hachiman "Seriously? I'm doing this?"

    scene bg karaoke_room day
    show yukino school_uniform mid_center pout at kan_ch01_stand(960) zorder 3
    with dissolve
    show head yukino school_uniform face_center pout
    voice "audio/voice/03/CMM/01/YUK/yuk005.ogg"
    yukino "It seems like you don't realize it, so I suppose I'll tell you. You're the center here, Hikigaya-kun."

    hide yukino
    show hiratsuka home mid_center happy at kan_ch01_stand(300) zorder 3
    show yui school_uniform mid_center happy at kan_ch01_stand(960) zorder 2
    show iroha school_uniform mid_center happy at kan_ch01_stand(1620) zorder 1
    with dissolve
    show head yukino school_uniform face_right vhappy
    voice "audio/voice/03/CMM/01/YUK/yuk006.ogg"
    yukino "The people gathered here right now are all people that are somehow connected to you and who've helped you."

    hide hiratsuka
    hide yui
    hide iroha
    show saika athletic mid_center vhappy at kan_ch01_stand(960) zorder 3
    show zaimokuza school_uniform mid_center happy at kan_ch01_stand(300) zorder 2
    show saki school_uniform mid_left happy at kan_ch01_stand(1620) zorder 1
    with dissolve
    show head yukino school_uniform face_right frown
    voice "audio/voice/03/CMM/01/YUK/yuk007.ogg"
    yukino "Yet having me or someone else taking the initiative for the toast would be bizarre, no?"

    hide saika
    hide zaimokuza
    hide saki
    show yukino school_uniform mid_right vhappy at kan_ch01_stand(960) zorder 3
    with dissolve
    show head yukino school_uniform face_right vhappy
    voice "audio/voice/03/CMM/01/YUK/yuk008.ogg"
    yukino "So I'll let you do the honors this time."

    hide head
    voice "audio/voice/03/CMM/01/HA/ha017.ogg"
    hachiman "Hah... Alright, I got it."

    play sound "audio/sfx/interactions/se01_00_message_ping.ogg"
    scene bg karaoke_room day at kan_cam(1.5, 13.33, 60)
    with dissolve
    voice "audio/voice/03/CMM/01/HA/ha018.ogg"
    hachiman "Ah... I'll start with the rundown first."

    voice "audio/voice/03/CMM/01/HA/ha019.ogg"
    hachiman "It looks like the CC liked the way we worked and with a letter of gratitude towards the school, we've been told that they'd rely on us if anything comes up in the future."

    voice "audio/voice/03/CMM/01/HA/ha020.ogg"
    hachiman "And since the school has to now acknowledge this as a track record for the service club, we've been officially recognized as a real club."

    voice "audio/voice/03/CMM/01/HA/ha021.ogg"
    hachiman "Looks like we'll be able to use the clubroom moving forward. And about Hiratsuka-sensei's situation in all this..."

    show head hiratsuka home face_left happy
    voice "audio/voice/03/CMM/01/SIZ/siz007.ogg"
    hiratsuka "Don't worry about me, Hikigaya. Go on."

    hide head
    voice "audio/voice/03/CMM/01/HA/ha022a.ogg"
    hachiman "That's it. All in all, we've finally reached a solution after a long haul."

    voice "audio/voice/03/CMM/01/HA/ha022b.ogg"
    hachiman "And to celebrate that and also reward ourselves, we've had this party set up. So I want all of you to have all the fun you can have."

    voice "audio/voice/03/CMM/01/HA/ha023.ogg"
    hachiman "And... Um..."

    voice "audio/voice/03/CMM/01/HA/ha024.ogg"
    hachiman "「…………」"

    voice "audio/voice/03/CMM/01/HA/ha025.ogg"
    hachiman "Thank you for helping me. I really appreciate it."

    voice "audio/voice/03/CMM/01/HA/ha026.ogg"
    hachiman "Cheers."

    scene bg karaoke_room day
    show yukino school_uniform mid_right vhappy at kan_ch01_stand(426) zorder 3
    show yui school_uniform mid_center vhappy at kan_ch01_stand(960) zorder 2
    show iroha school_uniform mid_left vhappy at kan_ch01_stand(1494) zorder 1
    with dissolve
    voice "audio/voice/03/CMM/01/MX/mx000.ogg"
    "Everyone" "Cheers!"

    scene ev karaoke_party a
    with dissolve
    voice "audio/voice/03/CMM/01/YUI/yui011.ogg"
    yui "Good work, Hikki!"

    voice "audio/voice/03/CMM/01/IR/ir009.ogg"
    iroha "You looked pretty sharp."

    voice "audio/voice/03/CMM/01/YUK/yuk009.ogg"
    yukino "So you can do it if you try. If you only put this much effort in usually, it'd save me a lot of nerves."

    voice "audio/voice/03/CMM/01/HA/ha027.ogg"
    hachiman "Alright, alright, you don't have to tell me that. You're making it worse."

    voice "audio/voice/03/CMM/01/SIZ/siz008.ogg"
    hiratsuka "You'll have to do this more than once when you become a proper member of society."

    voice "audio/voice/03/CMM/01/HA/ha028.ogg"
    hachiman "I won't. I'll be a stay-at-home husband."

    voice "audio/voice/03/CMM/01/SAK/sak004.ogg"
    saki "There he goes with that stupid shit again..."

    voice "audio/voice/03/CMM/01/SAI/sai005.ogg"
    saika "Haha, it's like him though."

    voice "audio/voice/03/CMM/01/ZA/za007.ogg"
    zaimokuza "Indeed. That's my sworn friend!"

    window auto hide
    play sound "audio/sfx/doors/se04_09_glass_door_open.ogg"
    play ambient "audio/sfx/steps/se00_14_group_walking_toward_1_ringing.ogg" noloop
    pause 2.0
    stop ambient fadeout 0.5
    voice "audio/voice/03/CMM/01/KO/ko000.ogg"
    komachi "Ah, there they are! Onii-chan!"

    voice "audio/voice/03/CMM/01/YUI/yui012.ogg"
    yui "Komachi-chan!"

    voice "audio/voice/03/CMM/01/TO/to000.ogg"
    tobe "Wassup, party people? We came to turn up! Y'all ready to throw your hands up!?"

    voice "audio/voice/03/CMM/01/MIU/mxu000.ogg"
    yumiko "Tch, shut up, Tobe."

    voice "audio/voice/03/CMM/01/HY/hy000.ogg"
    hayama "It seems like they're having plenty fun already. Maybe they don't need you, Tobe."

    voice "audio/voice/03/CMM/01/TO/to001.ogg"
    tobe "Wait, Hayato-kun! No way!"

    voice "audio/voice/03/CMM/01/IR/ir010.ogg"
    iroha "Ah, Hayama-senpai! The seat next to me is free so please feel free to take it~"

    voice "audio/voice/03/CMM/01/EB/eb000.ogg"
    ebina "Ah, Hikitani-kun is here! While everyone's having fun at the karaoke, the haya x hachi duo will slip into the night and...!"

    voice "audio/voice/03/CMM/01/MIU/mxu001.ogg"
    yumiko "Ebina. Put the mask back on, seriously. Come on."

    voice "audio/voice/03/CMM/01/YUI/yui013.ogg"
    yui "A-Ahaha... It got pretty lively all of a sudden, huh?"

    voice "audio/voice/03/CMM/01/YUK/yuk010.ogg"
    yukino "Yeah. However..."

    voice "audio/voice/03/CMM/01/HA/ha029.ogg"
    hachiman "Right. This isn't too bad once in a while."

    stop music fadeout 2.0
    scene black
    with dissolve
    pause 1.5
    return
