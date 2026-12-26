define ch01_yui_06_chat = (
    ("yui", 37, 122, 934, 187, "Hikki, where are you? I'm lined up at the register with Yukinon, but there's so many people(´；ω；`)"),
    ("hachiman", 318, 404, 928, 141, "I already paid for my stuff and I'm outside. I'll wait for you close to the exit."),
    ("yui", 557, 640, 656, 103, "Sorry!　Got it!　(*`・ω・)ゞ"),
)


label ch01_yui_06_shops:
    window auto hide
    play music "audio/bgm/bgm61_whoever_has_fun_wins_loop.ogg"
    scene bg theme_park_street day at kan_cam(1.5, 13.33, 33.33)
    with dissolve
    hachiman "(I somehow was able to buy Komachi a present, so I just have to link back up with them... Where are they?)"

    hachiman "(Let me try texting Yuigahama.)"

    play sound "audio/sfx/tech/se03_00l_phone_vibrate_loop.ogg"
    voice "audio/voice/01/YUI/06/HA/ha000.ogg"
    hachiman "There she goes..."

    window hide
    call screen kan_chapter_chat(ch01_yui_06_chat, 1)
    window auto

    hachiman "(The register? Yeah, there was actually quite a bit of people...)"

    play sound "audio/sfx/tech/se03_01_message_send.ogg"
    window hide
    call screen kan_chapter_chat(ch01_yui_06_chat, 2)

    call screen kan_chapter_chat(ch01_yui_06_chat, 3)
    window auto

    scene bg theme_park_street day
    show yukino coat far_center pout at kan_ch01_stand(1200) zorder 3
    show yui coat far_center vhappy at kan_ch01_stand(1494) zorder 2
    with dissolve
    show head yui coat face_center vhappy
    voice "audio/voice/01/YUI/06/YUI/yui000.ogg"
    yui "Oh, there he is! Hikki!"

    hide head
    voice "audio/voice/01/YUI/06/HA/ha001.ogg"
    hachiman "Yo."

    play sound "audio/sfx/steps/se00_15_group_walking_toward_2_ringing.ogg"
    stop sound
    show yukino coat mid_center annoyed at kan_ch01_stand(552)
    show yui coat mid_center happy at kan_ch01_stand(1368)
    with dissolve
    show head yukino coat face_center annoyed
    voice "audio/voice/01/YUI/06/YUK/yuk000.ogg"
    yukino "Sorry for making you wait."

    hide head
    voice "audio/voice/01/YUI/06/HA/ha002.ogg"
    hachiman "I didn't wait that long."

    voice "audio/voice/01/YUI/06/HA/ha003.ogg"
    hachiman "So? Did you buy what you wanted?"

    show yukino coat mid_center frown
    with dissolve
    show head yukino coat face_center frown
    voice "audio/voice/01/YUI/06/YUK/yuk001.ogg"
    yukino "Y-Yes, more or less..."

    hide head
    hachiman "(Oh? Well, I bet that would mean all the limited Pan-san merch. It's Yukinoshita after all.)"

    voice "audio/voice/01/YUI/06/HA/ha004.ogg"
    hachiman "What about you, Yuigahama?"

    show yui coat mid_left happy
    with dissolve
    show head yui coat face_left happy
    voice "audio/voice/01/YUI/06/YUI/yui001a.ogg"
    yui "I went with candy. Some for home and some for everyone. Ehehe, there was delicious looking cookies too, so I bought a ton of those!"

    voice "audio/voice/01/YUI/06/YUI/yui001b.ogg"
    yui "And I got some keyholders and some straps! I wonder if I should put these on my school bag."

    hide head
    hachiman "(You could. There are girls that put a bunch of those on their bags or phone cases. It jingles about and it's so annoying...)"

    hachiman "(Say, forget the bag, how do you deal with having those attached to your phone case? Isn't it bothering you with how heavy they are?)"

    hachiman "(If I ask those girls a question like that, I'd probably get responses ranging from \"Because it's trendy\", or \"What do you care?\" all the way to \"You're a creep, stop talking to me.\"...)"

    hachiman "(The persecution complex resulting in a counter-kill...)"

    show head yui coat face_left happy
    voice "audio/voice/01/YUI/06/YUI/yui002.ogg"
    yui "And what about you, Hikki? What did you buy for Komachi-chan?"

    hide head
    voice "audio/voice/01/YUI/06/HA/ha005.ogg"
    hachiman "Oh, I..."

    show yukino coat mid_right stare
    with dissolve
    show head yukino coat face_right stare
    voice "audio/voice/01/YUI/06/YUK/yuk002.ogg"
    yukino "Wait, I'll guess."

    hide head
    voice "audio/voice/01/YUI/06/HA/ha006.ogg"
    hachiman "R-Right..."

    hachiman "(Which reminds me, when we parted, they said they'd try to guess. Were they serious? I thought it was a joke, okay?)"

    show head yukino coat face_right stare
    voice "audio/voice/01/YUI/06/YUK/yuk003.ogg"
    yukino "Let's see... Is it... stationary?"

    show yui coat mid_left pout
    with dissolve
    show head yui coat face_left pout
    voice "audio/voice/01/YUI/06/YUI/yui003.ogg"
    yui "Ahaha. Yukinon, that would be too--"

    hide head
    voice "audio/voice/01/YUI/06/HA/ha007.ogg"
    hachiman "What? Who are you, really? Can you stop reading my mind?"

    show yui coat mid_center surprised
    with dissolve
    show head yui coat face_center surprised
    voice "audio/voice/01/YUI/06/YUI/yui004.ogg"
    yui "Eh!? No way! Her guess was spot on!?"

    show yukino coat mid_right frown
    with dissolve
    show head yukino coat face_right frown
    voice "audio/voice/01/YUI/06/YUK/yuk004.ogg"
    yukino "Unbelievable... To think you would actually buy something like that."

    hide head
    voice "audio/voice/01/YUI/06/HA/ha008.ogg"
    hachiman "No, I didn't buy stationary... Last night, when Komachi was pestering me to buy her something, I asked her if stationary was cool with her. She immediately rejected me and said it doesn't make her happy on a fundamental level."

    show yui coat mid_center pout
    with dissolve
    show head yui coat face_center pout
    voice "audio/voice/01/YUI/06/YUI/yui005.ogg"
    yui "I-I bet... Character designed mechanical pens are cute, but they're kind of hard to use... Right, Yukinon?"

    show yukino coat mid_center avoid
    with dissolve
    show head yukino coat face_center avoid
    voice "audio/voice/01/YUI/06/YUK/yuk005.ogg"
    yukino "I... don't think that's the case..."

    show yui coat mid_center surprised
    with dissolve
    show head yui coat face_center surprised
    voice "audio/voice/01/YUI/06/YUI/yui006.ogg"
    yui "Eh, really!?"

    hide head
    hachiman "(Could it be that Yukinoshita uses all kinds of Pan-san stationary when she's at home? I could totally see it...)"

    show yukino coat mid_center pout
    with dissolve
    show head yukino coat face_center pout
    voice "audio/voice/01/YUI/06/YUK/yuk006.ogg"
    yukino "And why don't you try to guess, Yuigahama-san?"

    show yui coat mid_left happy
    with dissolve
    show head yui coat face_left happy
    voice "audio/voice/01/YUI/06/YUI/yui007.ogg"
    yui "We're guessing what Hikki bought for Komachi-chan, right? Hm..."

    show yui coat mid_left pout
    with dissolve
    show head yui coat face_left pout
    voice "audio/voice/01/YUI/06/YUI/yui008.ogg"
    yui "A plushie? But that's not like Hikki... Maybe it's a keyholder or an accessory-type item? But I don't think Hikki could know what today's girls like at all..."

    hide head
    hachiman "(Yuigahama-san? Could you keep honest opinions like that to yourself? Did you really need to hurt me on a spiritual level...?)"

    show yui coat mid_left surprised
    with dissolve
    show head yui coat face_left surprised
    voice "audio/voice/01/YUI/06/YUI/yui009.ogg"
    yui "Oh! Maybe... a set of couples' rings?"

    hide head
    voice "audio/voice/01/YUI/06/HA/ha009.ogg"
    hachiman "「…………」"

    scene bg valentine_display day
    show yumiko coat mid_center unimpressed at kan_ch01_stand(552) zorder 3
    show ebina coat mid_center vhappy at kan_ch01_stand(1368) zorder 2
    with dissolve
    show head ebina coat face_center vhappy
    voice "audio/voice/01/YUI/06/EB/eb000.ogg"
    ebina "I recommend ones you can wear as a pair. I've heard people say they admire it."

    hide yumiko
    hide ebina
    show yui coat near_left happy at kan_ch01_stand(960) zorder 3
    with dissolve
    show head yui coat face_left happy
    voice "audio/voice/01/YUI/06/YUI/yui010.ogg"
    yui "What does Hikki-kun want?"

    scene bg theme_park_street day
    with dissolve
    hide head
    "After that, I went to look at the couples' rings again and they were pretty expensive, so I left them..."

    hachiman "(Maybe I should've bought them after all...? No, no, no. That would be too out there...)"

    show yukino coat mid_center pout at kan_ch01_stand(552) zorder 3
    show yui coat mid_center surprised at kan_ch01_stand(1368) zorder 2
    with dissolve
    show head yui coat face_center surprised
    voice "audio/voice/01/YUI/06/YUI/yui011.ogg"
    yui "Eh, wait, Hikki? Why did you go quiet all of a sudden? Did you actually buy them!?"

    show yukino coat mid_center happy
    with dissolve
    show head yukino coat face_center happy
    voice "audio/voice/01/YUI/06/YUK/yuk007.ogg"
    yukino "Hikigaya-kun. That's truly off putting. You've earned my disdain."

    hide head
    voice "audio/voice/01/YUI/06/HA/ha010.ogg"
    hachiman "I didn't buy them..."

    show yukino coat mid_right pout
    with dissolve
    show head yukino coat face_right pout
    voice "audio/voice/01/YUI/06/YUK/yuk008.ogg"
    yukino "But seeing as you went quiet, doesn't that indicate that she wasn't very far off the mark?"

    hide head
    voice "audio/voice/01/YUI/06/HA/ha011.ogg"
    hachiman "No, I mean..."

    show yui coat mid_center pout
    with dissolve
    show head yui coat face_center pout
    voice "audio/voice/01/YUI/06/YUI/yui012.ogg"
    yui "I-It's alright, it's alright! Even if it's something creepy, I'm sure Komachi-chan would be happy!"

    hide head
    voice "audio/voice/01/YUI/06/HA/ha012.ogg"
    hachiman "Hey? I was in the middle of talking? And once you call it creepy, trying to smooth it over with that follow up is too little too late..."

    show yukino coat mid_right vhappy
    with dissolve
    show head yukino coat face_right vhappy
    voice "audio/voice/01/YUI/06/YUK/yuk009.ogg"
    yukino "It can't be helped. No matter how cute the souvenir is, if Hikigaya-kun is the one giving it as a present, it loses half of it's charm. It would be hard for it to not be creepy."

    hide head
    voice "audio/voice/01/YUI/06/HA/ha013.ogg"
    hachiman "What's with that shitty mechanic? Anything I'm involved in gets an instant debuff. I'd make an insanely overpowered support if this was a game..."

    show yukino coat mid_center vhappy
    with dissolve
    show head yukino coat face_center vhappy
    voice "audio/voice/01/YUI/06/YUK/yuk010.ogg"
    yukino "Oh, I'm sorry. I would consider having a pessimist like yourself give a present that comes from the land of dreams itself close to fantasy. No lack of irony here. I think it's great."

    hide head
    voice "audio/voice/01/YUI/06/HA/ha014.ogg"
    hachiman "It's closer to horror as far as I'm concerned..."

    show yui coat mid_center happy
    with dissolve
    show head yui coat face_center happy
    voice "audio/voice/01/YUI/06/YUI/yui013.ogg"
    yui "So what did you buy in the end, Hikki?"

    hide head
    voice "audio/voice/01/YUI/06/HA/ha015.ogg"
    hachiman "..I went with candy too."

    show yukino coat mid_center pout
    with dissolve
    show head yukino coat face_center pout
    voice "audio/voice/01/YUI/06/YUK/yuk011.ogg"
    yukino "Innocuous. It's a sober approach. I think it's fine."

    hide head
    voice "audio/voice/01/YUI/06/HA/ha016.ogg"
    hachiman "Why thank you... So? What do we do next? Isshiki texted me earlier and it looks like the others are gearing up for lunch."

    show yui coat mid_left happy
    with dissolve
    show head yui coat face_left happy
    voice "audio/voice/01/YUI/06/YUI/yui014.ogg"
    yui "Then let's eat too. Honestly, I've been feeling pretty hungry since earlier."

    show yukino coat mid_center vhappy
    with dissolve
    show head yukino coat face_center vhappy
    voice "audio/voice/01/YUI/06/YUK/yuk012.ogg"
    yukino "Yeah. It's the perfect time, so let's have lunch."

    hide head
    voice "audio/voice/01/YUI/06/HA/ha017.ogg"
    hachiman "Which means we should check out the restaurants with a limited time Valentine's menu, right?"

    show yukino coat mid_right pout
    with dissolve
    show head yukino coat face_right pout
    voice "audio/voice/01/YUI/06/YUK/yuk013.ogg"
    yukino "Yes. I've already picked up on a few."

    show yui coat mid_right vhappy
    with dissolve
    show head yui coat face_right vhappy
    voice "audio/voice/01/YUI/06/YUI/yui015.ogg"
    yui "Oh, I know! Let me handle all of that!"

    hide head
    voice "audio/voice/01/YUI/06/HA/ha018.ogg"
    hachiman "Do you have somewhere you want to go?"

    show yui coat mid_right happy
    with dissolve
    show head yui coat face_right happy
    voice "audio/voice/01/YUI/06/YUI/yui016.ogg"
    yui "Yeah! Actually, I've come prepared."

    hide yui
    show yukino coat mid_right frown
    with dissolve
    show head yukino coat face_right frown
    voice "audio/voice/01/YUI/06/YUK/yuk014.ogg"
    yukino "「…………」"

    hide head
    hachiman "(Even if you hit me with that telling stare, I can't do much...)"

    hachiman "(...I'm kind of getting a bad feeling about this. Will it be alright?)"

    show head yui coat face_center happy
    voice "audio/voice/01/YUI/06/YUI/yui017.ogg"
    yui "Come on, you two! Over here!"

    hide head
    voice "audio/voice/01/YUI/06/HA/ha019.ogg"
    hachiman "R-Right..."

    return
