define ch01_iroha_06_chat = (
    ("iroha", 37, 122, 294, 105, "Goodnight"),
)


label ch01_iroha_06_clubroom:
    window auto hide
    scene bg clubroom day
    with dissolve
    "It's a new week. I head to the clubroom to start working on editing the leaflet. As I arrived, Yukinoshita and Yuigahama were talking about something."

    play music "audio/bgm/bgm61_whoever_has_fun_wins_loop.ogg"
    show yukino school_uniform mid_center pout at kan_ch01_stand(552) zorder 3
    show yui school_uniform mid_center happy at kan_ch01_stand(1368) zorder 2
    with dissolve
    voice "audio/voice/01/IRO/06/HA/ha000.ogg"
    hachiman "Wow, you're early."

    show yukino school_uniform mid_center surprised
    show yui school_uniform mid_center surprised
    with dissolve
    voice "audio/voice/01/IRO/06/MX/mx000.ogg"
    "Both" "「……」\n「……」"

    voice "audio/voice/01/IRO/06/HA/ha001.ogg"
    hachiman "Eh? What? You're giving me the \"We were having a private conversation that has nothing to do with you and now we can't talk about it, so read the room\" look... Am I in the way?"

    show yui school_uniform mid_left pout
    with dissolve
    show head yui school_uniform face_left pout
    voice "audio/voice/01/IRO/06/YUI/yui001.ogg"
    yui "N-No, not at all! I was just surprised someone came in all of a sudden! I thought it might be someone suspicious for a second!"

    hide head
    voice "audio/voice/01/IRO/06/HA/ha002.ogg"
    hachiman "Did you need to say that last part? It's just rubbing it in..."

    show yukino school_uniform mid_right stare
    with dissolve
    show head yukino school_uniform face_right stare
    voice "audio/voice/01/IRO/06/YUK/yuk001.ogg"
    yukino "If you don't want to be mistaken for someone suspicious, why don't you call out before entering?"

    hide head
    voice "audio/voice/01/IRO/06/HA/ha003.ogg"
    hachiman "It's Hikigaya Hachiman, I'm coming in! Like that? Forget suspicious, it feels like I'm a convict..."

    hachiman "(Prisoners have to ask the CO to do anything when they're serving time, right? Like asking to go to the bathroom. Is this a new kind of humiliation fetish? It doesn't sound that bad actually...)"

    show yukino school_uniform mid_right pout
    with dissolve
    show head yukino school_uniform face_right pout
    voice "audio/voice/01/IRO/06/YUK/yuk002.ogg"
    yukino "I was imagining something more like the military..."

    hide head
    voice "audio/voice/01/IRO/06/HA/ha004.ogg"
    hachiman "Both of them sound really bad. I want to be a househusband, you know?"

    voice "audio/voice/01/IRO/06/HA/ha005.ogg"
    hachiman "So, what were you two doing?"

    show head yui school_uniform face_left pout
    voice "audio/voice/01/IRO/06/YUI/yui002.ogg"
    yui "I mean... We were talking about what happened when we came back from Oceanside Harbor. About splitting the work for the stage event and the leaflet."

    show yui school_uniform mid_left happy
    with dissolve
    show head yui school_uniform face_left happy
    voice "audio/voice/01/IRO/06/YUI/yui003.ogg"
    yui "Me and Yukinon were just talking about where to start."

    show head yukino school_uniform face_right pout
    voice "audio/voice/01/IRO/06/YUK/yuk003.ogg"
    yukino "First off, so we don't overlap, let's discuss the contents of events that are already set to take place, the time slot we wish to use and what props and equipment we could use with the CC."

    show head yui school_uniform face_left happy
    voice "audio/voice/01/IRO/06/YUI/yui004.ogg"
    yui "Sounds good. There'd be things we can and can't do based on what we can use."

    hide head
    voice "audio/voice/01/IRO/06/HA/ha006.ogg"
    hachiman "Sorry for leaving it to you. I'll help as soon as I'm done."

    show yukino school_uniform mid_center pout
    with dissolve
    show head yukino school_uniform face_center pout
    voice "audio/voice/01/IRO/06/YUK/yuk004.ogg"
    yukino "...Alright. But don't worry too much about us. We would have to include you and Isshiki-san for the final decision on the stage event either way."

    voice "audio/voice/01/IRO/06/YUK/yuk005.ogg"
    yukino "More importantly, don't rush on the leaflet and make mistakes, okay?"

    hide head
    voice "audio/voice/01/IRO/06/HA/ha007.ogg"
    hachiman "I got it."

    show yui school_uniform mid_center pout
    with dissolve
    show head yui school_uniform face_center pout
    voice "audio/voice/01/IRO/06/YUI/yui005.ogg"
    yui "Say, Hikki. Are you sure you're supposed to be here?"

    hide head
    voice "audio/voice/01/IRO/06/HA/ha008.ogg"
    hachiman "Huh?"

    show head yukino school_uniform face_center pout
    voice "audio/voice/01/IRO/06/YUK/yuk006.ogg"
    yukino "Isshiki-san probably got mad at him and drove him out."

    show yui school_uniform mid_center happy
    with dissolve
    show head yui school_uniform face_center happy
    voice "audio/voice/01/IRO/06/YUI/yui006.ogg"
    yui "Oh, I see. Don't worry about it, Hikki!"

    hide head
    voice "audio/voice/01/IRO/06/HA/ha009.ogg"
    hachiman "What do you mean \"don't worry about it\"? Could you not decide what happened yourself and cheer me up?"

    voice "audio/voice/01/IRO/06/HA/ha010.ogg"
    hachiman "Anyway, I'm not exactly grasping the situation... What are you talking about?"

    show yukino school_uniform mid_center frown
    with dissolve
    show head yukino school_uniform face_center frown
    voice "audio/voice/01/IRO/06/YUK/yuk007.ogg"
    yukino "Didn't Isshiki-san tell you?"

    hide head
    voice "audio/voice/01/IRO/06/HA/ha011.ogg"
    hachiman "Tell me what...?"

    play sound "audio/sfx/doors/se04_307_club_door_open.ogg"
    scene bg clubroom day at kan_cam(1.5, 13.33, 113.3)
    show iroha school_uniform mid_right happy at kan_ch01_stand(960) zorder 3
    with dissolve
    show head iroha school_uniform face_right happy
    voice "audio/voice/01/IRO/06/IR/ir000.ogg"
    iroha "I'm coming in... Ah, there you are! Senpai! You're selling oil in a place like this? {i}{size=-8}T/N: Selling oil in Japanese means shooting the breeze/loafing on the job.{/size}{/i}"

    stop sound
    show head yukino school_uniform face_left frown
    voice "audio/voice/01/IRO/06/YUK/yuk008.ogg"
    yukino "\"Place like this\"...?"

    hide head
    voice "audio/voice/01/IRO/06/HA/ha012.ogg"
    hachiman "I'm not selling oil. And selling oil is all about talking the customer into buying, so it's work. Basically, I'm talking to people, so I'm not just loafing on the job."

    show iroha school_uniform mid_center annoyed
    with dissolve
    show head iroha school_uniform face_center annoyed
    voice "audio/voice/01/IRO/06/IR/ir001.ogg"
    iroha "Yeah, yeah. Please head to the bin and throw your sophistry there."

    hide head
    voice "audio/voice/01/IRO/06/HA/ha013.ogg"
    hachiman "Tough crowd..."

    show iroha school_uniform mid_left annoyed
    with dissolve
    show head iroha school_uniform face_left annoyed
    voice "audio/voice/01/IRO/06/IR/ir002.ogg"
    iroha "More importantly, why are you here and not in the Student Council room? I told you we would work on the leaflet there, didn't I?"

    hide head
    voice "audio/voice/01/IRO/06/HA/ha014.ogg"
    hachiman "Yeah, no. I haven't heard anything."

    show iroha school_uniform mid_left surprised
    with dissolve
    show head iroha school_uniform face_left surprised
    voice "audio/voice/01/IRO/06/IR/ir003.ogg"
    iroha "Eh? At lunch today, I told Yui-senpai to tell you because you weren't inside the classroom..."

    show head yui school_uniform face_center surprised
    voice "audio/voice/01/IRO/06/YUI/yui007.ogg"
    yui "Ah."

    scene bg clubroom day
    show yui school_uniform mid_center surprised at kan_ch01_stand(960) zorder 3
    with dissolve
    hide head
    voice "audio/voice/01/IRO/06/HA/ha015.ogg"
    hachiman "Um? Yuigahama-san?"

    show yui school_uniform mid_right pout
    with dissolve
    show head yui school_uniform face_right pout
    voice "audio/voice/01/IRO/06/YUI/yui008.ogg"
    yui "Sorry, Hikki! I completely forgot about it!"

    hide head
    voice "audio/voice/01/IRO/06/HA/ha016.ogg"
    hachiman "How come I'm the one person that was supposed to know and I don't... That just brought back memories of elementary school where I was the only one not invited to birthday parties..."

    show yui school_uniform mid_right sad
    with dissolve
    show head yui school_uniform face_right sad
    voice "audio/voice/01/IRO/06/YUI/yui009.ogg"
    yui "I-I'm sorry, okay? I-I told Yukinon about it in an e-mail, but I thought since we're in the same classroom that I should tell you in person..."

    show yui school_uniform mid_center pout
    with dissolve
    show head yui school_uniform face_center pout
    voice "audio/voice/01/IRO/06/YUI/yui010.ogg"
    yui "And you came into class like, just as the bell rang, so I wasn't able to!"

    hide head
    voice "audio/voice/01/IRO/06/HA/ha017.ogg"
    hachiman "Ah, yeah... I'm sorry, I think? I should've gotten back sooner, I guess?"

    hachiman "(I had nothing to do and escaped the classroom, but it backfired, huh...)"

    scene bg clubroom day at kan_cam(1.5, 13.33, 113.3)
    show iroha school_uniform mid_center sad at kan_ch01_stand(960) zorder 3
    with dissolve
    show head iroha school_uniform face_center sad
    voice "audio/voice/01/IRO/06/IR/ir004.ogg"
    iroha "Hah... Forget about it."

    show iroha school_uniform mid_center annoyed
    with dissolve
    show head iroha school_uniform face_center annoyed
    voice "audio/voice/01/IRO/06/IR/ir005.ogg"
    iroha "Anyway, come on, let's go to the Student Council room!"

    hide head
    voice "audio/voice/01/IRO/06/HA/ha018.ogg"
    hachiman "Eh? Can't we just do it here?"

    show iroha school_uniform mid_center sad
    with dissolve
    show head iroha school_uniform face_center sad
    voice "audio/voice/01/IRO/06/IR/ir006.ogg"
    iroha "It's not like we can't, but... won't it be distracting?"

    show head yukino school_uniform face_left pout
    voice "audio/voice/01/IRO/06/YUK/yuk009.ogg"
    yukino "That's right. We both have different work to do, so I think it would be best to do it in different rooms."

    show iroha school_uniform mid_left happy
    with dissolve
    show head iroha school_uniform face_left happy
    voice "audio/voice/01/IRO/06/IR/ir007.ogg"
    iroha "Look! Yukinoshita-senpai agrees, so let's go, senpai!"

    hide head
    voice "audio/voice/01/IRO/06/HA/ha019.ogg"
    hachiman "Ah... Before that, Isshiki."

    show iroha school_uniform mid_left surprised
    with dissolve
    show head iroha school_uniform face_left surprised
    voice "audio/voice/01/IRO/06/IR/ir008.ogg"
    iroha "Yes?"

    hide head
    voice "audio/voice/01/IRO/06/HA/ha020.ogg"
    hachiman "Give me your contact info."

    show iroha school_uniform mid_center surprised
    with dissolve
    show head iroha school_uniform face_center surprised
    voice "audio/voice/01/IRO/06/IR/ir009.ogg"
    iroha "Huh?"

    hide head
    voice "audio/voice/01/IRO/06/HA/ha021.ogg"
    hachiman "I mean... It would be troublesome if we miss each other like this again. Since we'll be working together, it'd spare us all kinds of trouble..."

    show iroha school_uniform mid_center worried
    with dissolve
    show head iroha school_uniform face_center worried
    voice "audio/voice/01/IRO/06/IR/ir010.ogg"
    iroha "Ah... Right! You're right!"

    hide head
    voice "audio/voice/01/IRO/06/HA/ha022.ogg"
    hachiman "So with that said, here. Save your info."

    show iroha school_uniform mid_center sad
    with dissolve
    show head iroha school_uniform face_center sad
    voice "audio/voice/01/IRO/06/IR/ir011.ogg"
    iroha "...That's crazy how you just give your phone without hesitating."

    hide head
    voice "audio/voice/01/IRO/06/HA/ha023.ogg"
    hachiman "I've got nothing to hide."

    show iroha school_uniform mid_left happy
    with dissolve
    show head iroha school_uniform face_left happy
    voice "audio/voice/01/IRO/06/IR/ir012.ogg"
    iroha "Well, it doesn't feel bad knowing someone trusts you enough to give you their phone."

    play sound "audio/sfx/tech/se03_01_message_send.ogg"
    scene bg school_rooftop day at kan_cam(1.8, 804.4, 28.89)
    with dissolve
    hide head
    hachiman "(Just about the only e-mails I get are from Komachi or marketing scams, so this isn't exactly a big a deal as she thinks it is, but looks like I ended up winning points off that misunderstanding.)"

    stop sound
    scene bg clubroom day at kan_cam(1.5, 13.33, 113.3)
    show iroha school_uniform mid_center happy at kan_ch01_stand(960) zorder 3
    with dissolve
    show head iroha school_uniform face_center happy
    voice "audio/voice/01/IRO/06/IR/ir013.ogg"
    iroha "Alright. I saved my info. Don't delete my contact by accident or something, okay?"

    hide head
    voice "audio/voice/01/IRO/06/HA/ha024.ogg"
    hachiman "I don't think there's anything you should worry about. I mostly hate using my phone. I probably won't even open the contacts app."

    show iroha school_uniform mid_center sad
    with dissolve
    show head iroha school_uniform face_center sad
    voice "audio/voice/01/IRO/06/IR/ir014.ogg"
    iroha "I don't know how I feel about that either..."

    show iroha school_uniform mid_left sad
    with dissolve
    show head iroha school_uniform face_left sad
    voice "audio/voice/01/IRO/06/IR/ir015.ogg"
    iroha "Not that I care either way, but you don't look like you have any friends to text, senpai."

    hide head
    voice "audio/voice/01/IRO/06/HA/ha025.ogg"
    hachiman "Well, you're right."

    show head iroha school_uniform face_left sad
    voice "audio/voice/01/IRO/06/IR/ir016.ogg"
    iroha "And you just readily admitted it..."

    hide head
    voice "audio/voice/01/IRO/06/HA/ha026.ogg"
    hachiman "Because it's the truth."

    show iroha school_uniform mid_left happy
    with dissolve
    show head iroha school_uniform face_left happy
    voice "audio/voice/01/IRO/06/IR/ir017.ogg"
    iroha "「…………」"

    voice "audio/voice/01/IRO/06/IR/ir018.ogg"
    iroha "It can't be helped. Then this cute kouhai will text her lonely senpai."

    show iroha school_uniform mid_left blush
    with dissolve
    show head iroha school_uniform face_left blush
    voice "audio/voice/01/IRO/06/IR/ir019.ogg"
    iroha "And I'll teach you how fun it can be texting a girl, senpai."

    hide head
    voice "audio/voice/01/IRO/06/HA/ha027.ogg"
    hachiman "What?"

    voice "audio/voice/01/IRO/06/MX/mx001.ogg"
    "Both" "「……」\n「……」"

    show iroha school_uniform mid_center happy
    with dissolve
    show head iroha school_uniform face_center happy
    voice "audio/voice/01/IRO/06/IR/ir020.ogg"
    iroha "Gossiping about love is really fun! At night, we can talk until we fall asleep! If we get closer and build a deeper bond like that, I think our work can go much smoother."

    hide head
    voice "audio/voice/01/IRO/06/HA/ha028.ogg"
    hachiman "Eh? Uh... Y-You think?"

    scene bg clubroom day
    show yukino school_uniform mid_center unimpressed at kan_ch01_stand(552) zorder 3
    show yui school_uniform mid_center unimpressed at kan_ch01_stand(1368) zorder 2
    with dissolve
    show head yukino school_uniform face_center unimpressed
    voice "audio/voice/01/IRO/06/YUK/yuk011.ogg"
    yukino "......Ahem!"

    hide head
    voice "audio/voice/01/IRO/06/HA/ha029.ogg"
    hachiman "W-What?"

    show yukino school_uniform mid_center stare
    with dissolve
    show head yukino school_uniform face_center stare
    voice "audio/voice/01/IRO/06/YUK/yuk012.ogg"
    yukino "You two insisted that allotting this work to you would be most effective, but it looks to me like the only thing you insist on doing is wasting time in idle chat."

    hide head
    voice "audio/voice/01/IRO/06/HA/ha030.ogg"
    hachiman "Idle chat? I mean, our work pretty much requires we exchange contact info."

    show yui school_uniform mid_left unimpressed
    with dissolve
    show head yui school_uniform face_left unimpressed
    voice "audio/voice/01/IRO/06/YUI/yui012a.ogg"
    yui "Hey, are you sure you want to text Hikki until you fall asleep!?"

    voice "audio/voice/01/IRO/06/YUI/yui012b.ogg"
    yui "Hikki seems like he wouldn't understand when you've fallen asleep and keep spam texting you! Won't that just suck, Iroha-chan!?"

    hide head
    voice "audio/voice/01/IRO/06/HA/ha031.ogg"
    hachiman "I mean, I know at least when to stop texting, alright...?"

    scene bg clubroom day at kan_cam(1.5, 13.33, 113.3)
    show iroha school_uniform mid_left happy at kan_ch01_stand(960) zorder 3
    with dissolve
    show head iroha school_uniform face_left happy
    voice "audio/voice/01/IRO/06/IR/ir021.ogg"
    iroha "Let's go on to the Student Council room then, senpai."

    hide head
    voice "audio/voice/01/IRO/06/HA/ha032.ogg"
    hachiman "R-Right, we should."

    show head iroha school_uniform face_left happy
    voice "audio/voice/01/IRO/06/IR/ir022.ogg"
    iroha "I'll be taking senpai for a bit then~"

    show head yukino school_uniform face_center sly
    voice "audio/voice/01/IRO/06/YUK/yuk013.ogg"
    yukino "{size=-6}Sure... Isshiki-san. You don't have to mind us, so go ahead and work that man until he's a tattered rag. When you're throwing him out, use the \"large-size refuse\" bin, will you? {i}{size=-8}T/N: \"large-size refuse\" also means useless man/husband that's considered a nuisance.{/size}{/i}{/size}"

    show iroha school_uniform mid_left vhappy
    with dissolve
    show head iroha school_uniform face_left vhappy
    voice "audio/voice/01/IRO/06/IR/ir023.ogg"
    iroha "Roger that."

    show head yui school_uniform face_right annoyed
    voice "audio/voice/01/IRO/06/YUI/yui013.ogg"
    yui "I-If you get sexually harassed in e-mails or get silent calls from Hikki, talk to me about it right away, okay!? I'll stand by you, okay!?"

    show iroha school_uniform mid_center vhappy
    with dissolve
    show head iroha school_uniform face_center vhappy
    voice "audio/voice/01/IRO/06/IR/ir024.ogg"
    iroha "Roger that."

    hide head
    "Can you not just accept that as is and agree? - Is what I wanted to say, but couldn't."

    "I felt like I had no choice but to resign myself and endure this feeling of wanting to run away."

    return
