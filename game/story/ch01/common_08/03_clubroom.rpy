label ch01_common_08_clubroom:
    play sound "audio/sfx/doors/se04_307_club_door_open.ogg"
    scene bg clubroom day
    show yui school_uniform mid_right vhappy at kan_ch01_stand(960) zorder 3
    with dissolve
    show head yui school_uniform face_right vhappy
    voice "audio/voice/01/CMM/08/YUI/yui008.ogg"
    yui "Yahallo! Sorry for the wait, Yukinon!"

    hide yui
    show yukino school_uniform mid_center pout at kan_ch01_stand(552) zorder 3
    show iroha school_uniform mid_left happy at kan_ch01_stand(1368) zorder 2
    with dissolve
    show head yukino school_uniform face_center pout
    voice "audio/voice/01/CMM/08/YUK/yuk000.ogg"
    yukino "Yuigahama-san, hello. You came too, Hikigaya-kun."

    hide head
    voice "audio/voice/01/CMM/08/HA/ha009.ogg"
    hachiman "Yeah."

    show iroha school_uniform mid_left annoyed
    with dissolve
    show head iroha school_uniform face_left annoyed
    voice "audio/voice/01/CMM/08/IR/ir000.ogg"
    iroha "Senpai, you're late!"

    hide head
    hachiman "(Why are you even here before us, Irohasu?)"

    show head yui school_uniform face_center vhappy
    voice "audio/voice/01/CMM/08/YUI/yui009.ogg"
    yui "Good work, Iroha-chan. Thanks for yesterday."

    show iroha school_uniform mid_center vhappy
    with dissolve
    show head iroha school_uniform face_center vhappy
    voice "audio/voice/01/CMM/08/IR/ir001.ogg"
    iroha "It was nothing at all."

    stop music fadeout 0.4
    play sound "audio/sfx/interactions/se01_21_cup_set_down.ogg"
    hide iroha
    show yukino school_uniform mid_left pout at kan_ch01_stand(960)
    with dissolve
    show head yukino school_uniform face_left pout
    voice "audio/voice/01/CMM/08/YUK/yuk001.ogg"
    yukino "Now, before we get into the issue at hand... Hikigaya-kun."

    play music "audio/bgm/bgm29_service_club_awaits_requests_loop.ogg"
    voice "audio/voice/01/CMM/08/YUK/yuk002.ogg"
    yukino "We have to come up with ideas for the pamphlet and we have to do a stage feature for the Valentine's day festival, correct?"

    hide head
    voice "audio/voice/01/CMM/08/HA/ha010.ogg"
    hachiman "Yeah."

    show yukino school_uniform mid_center pout
    with dissolve
    show head yukino school_uniform face_center pout
    voice "audio/voice/01/CMM/08/YUK/yuk003.ogg"
    yukino "I have a proposal then. Are we okay with tackling the pamphlet first?"

    scene bg clubroom day at kan_cam(1.5, 13.33, 113.3)
    show iroha school_uniform mid_center sad at kan_ch01_stand(1368) zorder 3
    show yui school_uniform mid_center happy at kan_ch01_stand(552) zorder 2
    with dissolve
    show head iroha school_uniform face_center sad
    voice "audio/voice/01/CMM/08/IR/ir002.ogg"
    iroha "Ah, yeah, that crossed my mind too."

    show yui school_uniform mid_center surprised
    with dissolve
    show head yui school_uniform face_center surprised
    voice "audio/voice/01/CMM/08/YUI/yui010.ogg"
    yui "Eh? Why?"

    scene bg clubroom day
    show yukino school_uniform mid_center pout at kan_ch01_stand(960) zorder 3
    with dissolve
    show head yukino school_uniform face_center pout
    voice "audio/voice/01/CMM/08/YUK/yuk004.ogg"
    yukino "We have a lot more time to work with when it comes to the stage feature. Coming at it from an angle of limited time and human resources, I think it'd be more effective to start from the pamphlet."

    show head yui school_uniform face_right pout
    voice "audio/voice/01/CMM/08/YUI/yui011.ogg"
    yui "Ah, yeah if we suddenly start doing both at the same time, we might not get either done..."

    show head iroha school_uniform face_center happy
    voice "audio/voice/01/CMM/08/IR/ir003.ogg"
    iroha "I think Yukinoshita senpai's plan will work fine. Even if worst comes to worst, I think we'll manage the stage event somehow until the day of."

    hide head
    voice "audio/voice/01/CMM/08/HA/ha011.ogg"
    hachiman "I think so too. Let's start from the pamphlet then."

    show yukino school_uniform mid_left pout
    with dissolve
    show head yukino school_uniform face_left pout
    voice "audio/voice/01/CMM/08/YUK/yuk005.ogg"
    yukino "Yes. About the ideas for the leaflet... Who's going first?"

    scene bg clubroom day at kan_cam(1.5, 13.33, 113.3)
    show yui school_uniform near_right happy at kan_ch01_stand(960) zorder 3
    with dissolve
    show head yui school_uniform face_right happy
    voice "audio/voice/01/CMM/08/YUI/yui012.ogg"
    yui "Right here! Me!"

    show head yukino school_uniform face_right pout
    voice "audio/voice/01/CMM/08/YUK/yuk006.ogg"
    yukino "Let's start with Yuigahama-san then."

    show yui school_uniform near_left vhappy
    with dissolve
    show head yui school_uniform face_left vhappy
    voice "audio/voice/01/CMM/08/YUI/yui013.ogg"
    yui "A special about fancy sweets!"

    hide head
    voice "audio/voice/01/CMM/08/HA/ha012.ogg"
    hachiman "Do you even know what we're talking about? It's couple oriented. If it's only sweets, it's just girl oriented."

    show yui school_uniform near_left pout
    with dissolve
    show head yui school_uniform face_left pout
    $ kan_face_at(2.3, "yui happy")
    voice "audio/voice/01/CMM/08/YUI/yui014.ogg"
    yui "I-I know! Not just sweets, we'll put all the shops in Chiba that do special Valentine's day ones!"

    show head iroha school_uniform face_left surprised
    voice "audio/voice/01/CMM/08/IR/ir004.ogg"
    iroha "Oh, that sounds interesting, but every shop in Chiba is a little..."

    hide head
    voice "audio/voice/01/CMM/08/HA/ha013.ogg"
    hachiman "We're going beyond a leaflet and into straight up magazine territory..."

    show head yukino school_uniform face_center annoyed
    voice "audio/voice/01/CMM/08/YUK/yuk007.ogg"
    yukino "That's right. The scope of materials is too large and we don't have too much time... Let's give up on that for now, Yuigahama-san."

    show yui school_uniform near_center sad
    with dissolve
    show head yui school_uniform face_center sad
    voice "audio/voice/01/CMM/08/YUI/yui015.ogg"
    yui "I thought it was a really good idea, too..."

    scene bg clubroom day
    show yukino school_uniform mid_center annoyed at kan_ch01_stand(960) zorder 3
    with dissolve
    hide head
    voice "audio/voice/01/CMM/08/HA/ha014.ogg"
    hachiman "What do you got, Yukinoshita?"

    show yukino school_uniform mid_right pout
    with dissolve
    show head yukino school_uniform face_right pout
    voice "audio/voice/01/CMM/08/YUK/yuk008.ogg"
    yukino "I think we can anchor it around popular spots in Chiba."

    hide head
    voice "audio/voice/01/CMM/08/HA/ha015.ogg"
    hachiman "That sounds pretty sober."

    show yukino school_uniform mid_right stare
    with dissolve
    show head yukino school_uniform face_right stare
    voice "audio/voice/01/CMM/08/YUK/yuk009.ogg"
    yukino "We don't have to innovate."

    show head iroha school_uniform face_left happy
    voice "audio/voice/01/CMM/08/IR/ir005.ogg"
    iroha "There's a lot of popular spots in Chiba, but have you decide where specifically, Yukinoshita-senpai?"

    show yukino school_uniform mid_center pout
    with dissolve
    show head yukino school_uniform face_center pout
    voice "audio/voice/01/CMM/08/YUK/yuk010.ogg"
    yukino "One of the places I'm thinking of is Destiny Land."

    scene bg clubroom day at kan_cam(1.5, 13.33, 113.3)
    show yui school_uniform mid_center vhappy at kan_ch01_stand(552) zorder 3
    show iroha school_uniform mid_left happy at kan_ch01_stand(1368) zorder 2
    with dissolve
    show head yui school_uniform face_center vhappy
    voice "audio/voice/01/CMM/08/YUI/yui016.ogg"
    yui "Woah! Yukinon, we have to put that one on there!"

    show head yukino school_uniform face_center pout
    voice "audio/voice/01/CMM/08/YUK/yuk011.ogg"
    yukino "Yes. Around that time, they'll be well into Valentine's day specials as well."

    hide head
    hachiman "(In Yukinoshita's case, I feel like she's just after a Valentine's day edition pan-san. Is that just me? Okay.)"

    show iroha school_uniform mid_center happy
    with dissolve
    show head iroha school_uniform face_center happy
    voice "audio/voice/01/CMM/08/IR/ir006.ogg"
    iroha "What other places were you considering?"

    show head yukino school_uniform face_center sad
    voice "audio/voice/01/CMM/08/YUK/yuk012.ogg"
    yukino "We'll consider other suitable places as we come across them and examine them individually."

    hide head
    hachiman "(Yukinoshita, you're just after Destiny Land... She's becoming a pan-san fangirl who just has to see the new Valentine's day version...)"

    hide yui
    show iroha school_uniform near_center happy at kan_ch01_stand(960) zorder 3
    with dissolve
    show head iroha school_uniform face_center happy
    voice "audio/voice/01/CMM/08/IR/ir007.ogg"
    iroha "I guess that means I'm next."

    show iroha school_uniform near_center vhappy
    with dissolve
    show head iroha school_uniform face_center vhappy
    voice "audio/voice/01/CMM/08/IR/ir008.ogg"
    iroha "You guessed it! Methods to increase success rate of confessions, sorted into ty--"

    hide head
    voice "audio/voice/01/CMM/08/HA/ha016.ogg"
    hachiman "Rejected."

    show iroha school_uniform near_center annoyed
    with dissolve
    show head iroha school_uniform face_center annoyed
    voice "audio/voice/01/CMM/08/IR/ir009.ogg"
    iroha "Wait, why!?"

    hide head
    voice "audio/voice/01/CMM/08/HA/ha017.ogg"
    hachiman "I don't see anything but the CC tossing that back at us with a cringe on their faces."

    hachiman "(Besides, why are those types of columns popular? They tout how love is different for each person, but they sure love stereotypes, don't they? It's bizarre, honestly...)"

    hachiman "(And forget about Isshiki, I'm worried an article like that would gouge out every man's heart. It's scary just imagining it...)"

    show iroha school_uniform near_left pout
    with dissolve
    show head iroha school_uniform face_left pout
    voice "audio/voice/01/CMM/08/IR/ir010.ogg"
    iroha "Grrr... Fine. Go ahead, senpai."

    scene bg clubroom day
    show yukino school_uniform mid_center pout at kan_ch01_stand(552) zorder 3
    show yui school_uniform mid_center happy at kan_ch01_stand(1368) zorder 2
    with dissolve
    hide head
    voice "audio/voice/01/CMM/08/HA/ha018.ogg"
    hachiman "Since we're doing couple oriented stuff, can't we just go with chill places you can relax?"

    show yukino school_uniform mid_right pout
    with dissolve
    show head yukino school_uniform face_right pout
    voice "audio/voice/01/CMM/08/YUK/yuk013.ogg"
    yukino "Oh my. That's a surprisingly decent idea coming from Hikigaya-kun."

    hide head
    voice "audio/voice/01/CMM/08/HA/ha019.ogg"
    hachiman "I think it's a pretty normal suggestion no matter who it comes from..."

    show yui school_uniform mid_left happy
    with dissolve
    show head yui school_uniform face_left happy
    voice "audio/voice/01/CMM/08/YUI/yui017.ogg"
    yui "Hikki, you said you couldn't come up with anything before we went to club."

    hide head
    voice "audio/voice/01/CMM/08/HA/ha020.ogg"
    hachiman "Well I just thought of it. A flash idea."

    scene bg clubroom day at kan_cam(1.5, 13.33, 113.3)
    show iroha school_uniform near_right vhappy at kan_ch01_stand(960) zorder 3
    with dissolve
    show head iroha school_uniform face_right vhappy
    voice "audio/voice/01/CMM/08/IR/ir011.ogg"
    iroha "Pff, \"flash idea\". So dumb..."

    hide head
    voice "audio/voice/01/CMM/08/HA/ha021.ogg"
    hachiman "Hey? Can you not bully me while trailing off like that?"

    show iroha school_uniform near_center happy
    with dissolve
    show head iroha school_uniform face_center happy
    voice "audio/voice/01/CMM/08/IR/ir012.ogg"
    iroha "Mhm. Excuse me. Now we just need to brush up that flash idea, drop it into our scheme and that'll give us the fix."

    hide head
    voice "audio/voice/01/CMM/08/HA/ha022.ogg"
    hachiman "She's totally bullying me..."

    scene bg clubroom day
    show yukino school_uniform mid_right pout at kan_ch01_stand(960) zorder 3
    show yui school_uniform mid_center happy at kan_ch01_stand(426) zorder 2
    show iroha school_uniform mid_center happy at kan_ch01_stand(1494) zorder 1
    with dissolve
    show head yukino school_uniform face_right pout
    voice "audio/voice/01/CMM/08/YUK/yuk014.ogg"
    yukino "By the way, Hikigaya-kun. By places you can relax, what do you mean exactly?"

    hide head
    voice "audio/voice/01/CMM/08/HA/ha023.ogg"
    hachiman "Home."

    show yukino school_uniform mid_right happy
    show yui school_uniform mid_center frown
    show iroha school_uniform mid_center annoyed
    with dissolve
    voice "audio/voice/01/CMM/08/MX/mx000.ogg"
    show yukino speaking
    show yui speaking
    show iroha speaking
    "Everybody" "Rejected. Rejected! No."
    show yukino -speaking
    show yui -speaking
    show iroha -speaking

    show yukino school_uniform mid_right unimpressed
    show yui school_uniform mid_right sad
    show iroha school_uniform mid_left sad
    with dissolve
    show head yui school_uniform face_right sad
    voice "audio/voice/01/CMM/08/YUI/yui019.ogg"
    yui "We can't really settle on what direction we should go..."

    show head iroha school_uniform face_left sad
    voice "audio/voice/01/CMM/08/IR/ir014.ogg"
    iroha "Riiight......"

    hide head
    voice "audio/voice/01/CMM/08/HA/ha024.ogg"
    hachiman "Let's call in some help."

    show yukino school_uniform mid_right stare
    with dissolve
    show head yukino school_uniform face_right stare
    voice "audio/voice/01/CMM/08/YUK/yuk016.ogg"
    yukino "Right. We won't get anywhere like this."

    show yui school_uniform mid_right pout
    with dissolve
    show head yui school_uniform face_right pout
    voice "audio/voice/01/CMM/08/YUI/yui020.ogg"
    yui "But who would we call?"

    hide head
    voice "audio/voice/01/CMM/08/HA/ha025.ogg"
    hachiman "Leave that to me."

    stop music fadeout 0.4
    play ambient "audio/sfx/tech/se03_310l_phone_ringing_loop.ogg" loop
    stop ambient
    play music "audio/bgm/bgm61_whoever_has_fun_wins_loop.ogg"
    hide yukino
    hide yui
    hide iroha
    show saika athletic mid_center vhappy at kan_ch01_stand(960) zorder 3
    with dissolve
    show head saika athletic face_center vhappy
    voice "audio/voice/01/CMM/08/SAI/sai000.ogg"
    saika "I'm here, Hachiman."

    hide head
    voice "audio/voice/01/CMM/08/HA/ha026.ogg"
    hachiman "Right, sorry I suddenly called you here like this."

    show saika athletic mid_center happy
    with dissolve
    show head saika athletic face_center happy
    voice "audio/voice/01/CMM/08/SAI/sai001.ogg"
    saika "Don't worry about it at all."

    play sound "audio/sfx/doors/se04_307_club_door_open.ogg"
    hide saika
    show yui school_uniform mid_right vhappy at kan_ch01_stand(1368) zorder 3
    show saki school_uniform mid_center pout at kan_ch01_stand(552) zorder 2
    with dissolve
    show head yui school_uniform face_right vhappy
    voice "audio/voice/01/CMM/08/YUI/yui021.ogg"
    yui "Sorry for the wait! Saki was still in the classroom, so I brought her!"

    show saki school_uniform mid_center sad
    with dissolve
    show head saki school_uniform face_center sad
    voice "audio/voice/01/CMM/08/SAK/sak000.ogg"
    saki "Hah, what the hell is this..."

    hide head
    voice "audio/voice/01/CMM/08/HA/ha027.ogg"
    hachiman "Sorry, Kawasaki. Please help us."

    show saki school_uniform mid_center annoyed
    with dissolve
    show head saki school_uniform face_center annoyed
    voice "audio/voice/01/CMM/08/SAK/sak001.ogg"
    saki "Ah... I don't really mind helping or anything."

    play sound "audio/sfx/doors/se04_307_club_door_open.ogg"
    hide yui
    hide saki
    show iroha school_uniform mid_center happy at kan_ch01_stand(1368) zorder 3
    show hiratsuka school_uniform mid_center happy at kan_ch01_stand(552) zorder 2
    with dissolve
    show head iroha school_uniform face_center happy
    voice "audio/voice/01/CMM/08/IR/ir015.ogg"
    iroha "I brought Hiratsuka-sensei."

    show head hiratsuka school_uniform face_center happy
    voice "audio/voice/01/CMM/08/SIZ/siz000.ogg"
    hiratsuka "Looks like you ran into some trouble."

    show head yukino school_uniform face_center annoyed
    voice "audio/voice/01/CMM/08/YUK/yuk017.ogg"
    yukino "Yes. Sorry, it would be great if you could help us."

    show hiratsuka school_uniform mid_left happy
    with dissolve
    show head hiratsuka school_uniform face_left happy
    voice "audio/voice/01/CMM/08/SIZ/siz001.ogg"
    hiratsuka "Don't worry about it. I carry part of the responsibility here."

    hide iroha
    hide hiratsuka
    with dissolve
    hide head
    hachiman "(With this much people, it'll work out somehow.)"

    show saika athletic mid_right happy at kan_ch01_stand(960) zorder 3
    with dissolve
    show head saika athletic face_right happy
    voice "audio/voice/01/CMM/08/SAI/sai002.ogg"
    saika "So, Hachiman. What did you need help with?"

    hide head
    voice "audio/voice/01/CMM/08/HA/ha028.ogg"
    hachiman "Yeah, I'll explain."

    hide saika
    with dissolve
    "After briefly running it past these three and talking it out, we reached a conclusion. We landed on \"Recommended Date Spots for Valentine's day.\"."

    voice "audio/voice/01/CMM/08/HA/ha029.ogg"
    hachiman "Now, where do we start from here... Do any of you have any place you want to suggest?"

    show yukino school_uniform mid_left pout at kan_ch01_stand(960) zorder 3
    with dissolve
    show head yukino school_uniform face_left pout
    voice "audio/voice/01/CMM/08/YUK/yuk018.ogg"
    yukino "Destiny Land it is."

    show yui school_uniform mid_right vhappy at kan_ch01_stand(426) zorder 2
    with dissolve
    show head yui school_uniform face_right vhappy
    voice "audio/voice/01/CMM/08/YUI/yui022.ogg"
    yui "I'll go with Destiny Sea!"

    show iroha school_uniform mid_center vhappy at kan_ch01_stand(1494) zorder 1
    with dissolve
    show head iroha school_uniform face_center vhappy
    voice "audio/voice/01/CMM/08/IR/ir016.ogg"
    iroha "Doesn't the Chiba Oceanside Harbor have a nice ring to it?"

    hide yukino
    hide yui
    hide iroha
    show saika athletic mid_center happy at kan_ch01_stand(960) zorder 3
    with dissolve
    show head saika athletic face_center happy
    voice "audio/voice/01/CMM/08/SAI/sai003.ogg"
    saika "I'm thinking of a climbing gym. Not a huge one, though..."

    show saki school_uniform mid_center blush at kan_ch01_stand(426) zorder 2
    with dissolve
    show head saki school_uniform face_center blush
    voice "audio/voice/01/CMM/08/SAK/sak002.ogg"
    saki "I say the zoo... My... little sister wanted to go..."

    show hiratsuka school_uniform mid_left happy at kan_ch01_stand(1494) zorder 1
    with dissolve
    show head hiratsuka school_uniform face_left happy
    voice "audio/voice/01/CMM/08/SIZ/siz002.ogg"
    hiratsuka "I was thinking of introducing gourmet spots. What do you think, Hikigaya?"

    scene bg sky day
    with dissolve
    hide head
    voice "audio/voice/01/CMM/08/HA/ha030.ogg"
    hachiman "Home sounds good to me."

    scene bg clubroom day at kan_cam(1.5, 13.33, 113.3)
    show yukino school_uniform mid_left frown at kan_ch01_stand(960) zorder 3
    show yui school_uniform mid_center pout at kan_ch01_stand(426) zorder 2
    show iroha school_uniform mid_center sad at kan_ch01_stand(1494) zorder 1
    with dissolve
    show head yukino school_uniform face_left frown
    voice "audio/voice/01/CMM/08/YUK/yuk019.ogg"
    yukino "He never learns..."

    show head iroha school_uniform face_center sad
    voice "audio/voice/01/CMM/08/IR/ir017.ogg"
    iroha "He's adamant, I'll give him that..."

    show head hiratsuka school_uniform face_center unimpressed
    voice "audio/voice/01/CMM/08/SIZ/siz003.ogg"
    hiratsuka "Why did you think we'd accept that to begin with?"

    show yui school_uniform mid_right pout
    with dissolve
    show head yui school_uniform face_right pout
    voice "audio/voice/01/CMM/08/YUI/yui023.ogg"
    yui "U-Um... A date at home special? Or something like that might work?"

    show yukino school_uniform mid_right stare
    with dissolve
    show head yukino school_uniform face_right stare
    voice "audio/voice/01/CMM/08/YUK/yuk020.ogg"
    yukino "That's a wonderful follow-up, Yuigahama-san, but unfortunately, it completely misses the point... So, Hikigaya-kun, try again."

    hide head
    voice "audio/voice/01/CMM/08/HA/ha031.ogg"
    hachiman "R-Right. I mean, I really, honestly can't think of anything this time around."

    scene bg clubroom day
    show hiratsuka school_uniform mid_center happy at kan_ch01_stand(960) zorder 3
    with dissolve
    show head hiratsuka school_uniform face_center happy
    voice "audio/voice/01/CMM/08/SIZ/siz004.ogg"
    hiratsuka "Well, it happens."

    voice "audio/voice/01/CMM/08/SIZ/siz005.ogg"
    hiratsuka "Then, Hikigaya. Pick which one you like better from the ones we listed."

    hide head
    voice "audio/voice/01/CMM/08/HA/ha032.ogg"
    hachiman "Why am I the one picking...?"

    show hiratsuka school_uniform mid_left happy
    with dissolve
    show head hiratsuka school_uniform face_left happy
    voice "audio/voice/01/CMM/08/SIZ/siz006.ogg"
    hiratsuka "If you're not going to suggest anything, you'll have to contribute some other way. Someone will have to make that decision anyway."

    hide head
    voice "audio/voice/01/CMM/08/HA/ha033.ogg"
    hachiman "I see... Well, if it's come to this..."

    show head hiratsuka school_uniform face_left happy
    voice "audio/voice/01/CMM/08/SIZ/siz007.ogg"
    hiratsuka "We don't have much time for this and it'd be difficult to visit all of these places. So choose one."

    hide head
    voice "audio/voice/01/CMM/08/HA/ha034.ogg"
    hachiman "Quite the responsibility..."

    show hiratsuka school_uniform mid_center happy
    with dissolve
    show head hiratsuka school_uniform face_center happy
    voice "audio/voice/01/CMM/08/SIZ/siz008.ogg"
    hiratsuka "Of course, if your idea doesn't get picked, don't hold it against him."

    scene bg clubroom day at kan_cam(1.5, 13.33, 113.3)
    show yukino school_uniform mid_left pout at kan_ch01_stand(960) zorder 3
    show yui school_uniform mid_center happy at kan_ch01_stand(426) zorder 2
    show iroha school_uniform mid_center happy at kan_ch01_stand(1494) zorder 1
    with dissolve
    show head yukino school_uniform face_left pout
    voice "audio/voice/01/CMM/08/YUK/yuk021.ogg"
    yukino "Understood."

    show yui school_uniform mid_center vhappy
    with dissolve
    show head yui school_uniform face_center vhappy
    voice "audio/voice/01/CMM/08/YUI/yui024.ogg"
    yui "Go, Hikki!"

    show iroha school_uniform mid_left vhappy
    with dissolve
    show head iroha school_uniform face_left vhappy
    voice "audio/voice/01/CMM/08/IR/ir018.ogg"
    iroha "I'm counting on you, senpai."

    hide head
    hachiman "(The pressure I'm getting from everyone is crazy... I hate this, it's so Scary...)"

    scene bg clubroom day
    with dissolve
    voice "audio/voice/01/CMM/08/HA/ha035.ogg"
    hachiman "Alright... Well, if I had to pick..."

    window hide
    python:
        kan_story_choices[KanPrompt.OUTING.value] = kan_story_cards(KAN_OUTING_CARDS, {
            outing for outing in KAN_OUTING_CARDS
            if kan_outing_unlocked(outing, kan_story_choices, persistent.kan_cleared_endings)
        })
    window auto
    return


label ch01_common_08_destiny_sea:
    scene bg clubroom day at kan_cam(1.5, 13.33, 113.3)
    show yui school_uniform mid_center vhappy at kan_ch01_stand(960) zorder 3
    with dissolve
    show head yui school_uniform face_center vhappy
    $ kan_face_at(1.6, "yui pout")
    voice "audio/voice/01/CMM/08/YUI/yui025.ogg"
    yui "Yay! Eh? But, is that really okay?"

    hide head
    voice "audio/voice/01/CMM/08/HA/ha039.ogg"
    hachiman "I was debating between this and Destiny Land, but... I'm pretty sure they say Destiny Sea is more geared towards adults and couples, right?"

    show yui school_uniform mid_left vhappy
    with dissolve
    show head yui school_uniform face_left vhappy
    voice "audio/voice/01/CMM/08/YUI/yui026.ogg"
    yui "Yeah! They do! I didn't think you'd know that, Hikki!"

    hide head
    voice "audio/voice/01/CMM/08/HA/ha040.ogg"
    hachiman "Well, if it has to do with Chiba, I'll probably know."

    show yui school_uniform mid_left frown
    with dissolve
    show head yui school_uniform face_left frown
    voice "audio/voice/01/CMM/08/YUI/yui027.ogg"
    yui "That's not Chiba, it's the land of dreams!"

    hide head
    hachiman "(...Besides, we made a promise when we went to gather material on Destiny Land before.)"

    show yui school_uniform mid_right vhappy
    with dissolve
    show head yui school_uniform face_right vhappy
    voice "audio/voice/01/CMM/08/YUI/yui028.ogg"
    yui "......Ehehe."

    show head hiratsuka school_uniform face_center vhappy
    voice "audio/voice/01/CMM/08/SIZ/siz010.ogg"
    hiratsuka "Alright. Destiny Sea it is then!"

    hide head
    return
