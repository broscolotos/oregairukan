label ch02_hiratsuka_04_infirmary:
    window auto hide Dissolve(0.1)
    scene black
    with ImageDissolve(im.Scale("images/mask/gradient_vertical.webp", 1920, 1080), 0.3, 64, reverse=True)
    stop ambient
    play sound "audio/sfx/interactions/se01_55_dizzy_wobble.ogg"
    play ambient "audio/sfx/large-group/se05_301_dizzy_thump.ogg" noloop
    pause 4.6
    play music "audio/bgm/bgm47_bonds_snap_without_warning_loop.ogg"
    scene bg infirmary day at kan_cam(1.5, 13.33, 260)
    with Dissolve(1.0)
    voice "audio/voice/02/SIZ/04/HA/ha001.ogg"
    hachiman "「…………」"

    voice "audio/voice/02/SIZ/04/HA/ha002.ogg"
    hachiman "Ow... Where am I?"

    hide head
    window auto hide Dissolve(0.5)
    pause 1.3
    scene bg infirmary day
    show yui school_uniform mid_center sad at kan_ch01_stand(960) zorder 3
    with Dissolve(0.5)
    show head yui school_uniform face_center sad
    voice "audio/voice/02/SIZ/04/YUI/yui000.ogg"
    yui "Ah, he finally woke up! Are you okay, Hikki!?"

    hide head
    voice "audio/voice/02/SIZ/04/HA/ha003.ogg"
    hachiman "Yuigahama?"

    hachiman "(Where are we...? The nurse's office?)"

    show yui school_uniform mid_left pout
    with dissolve
    show head yui school_uniform face_left pout
    voice "audio/voice/02/SIZ/04/YUI/yui001.ogg"
    yui "Don't you remember? You collapsed in the hallway and got carried here."

    hide head
    voice "audio/voice/02/SIZ/04/HA/ha004.ogg"
    hachiman "Eh? Seriously?"

    show yukino school_uniform mid_right annoyed at kan_ch01_stand(552) zorder 3
    show yui school_uniform mid_left pout at kan_ch01_stand(1368) zorder 2
    with dissolve
    show head yukino school_uniform face_right annoyed
    voice "audio/voice/02/SIZ/04/YUK/yuk000.ogg"
    yukino "Yes. They said it's just anemia, but... are you alright?"

    hide head
    voice "audio/voice/02/SIZ/04/HA/ha005.ogg"
    hachiman "Yeah. I guess there's nothing really wrong with me. My head is spinning for some reason though."

    show yui school_uniform mid_left sad
    with dissolve
    show head yui school_uniform face_left sad
    voice "audio/voice/02/SIZ/04/YUI/yui002.ogg"
    yui "There's definitely something wrong then! Should we take him to the hospital? Do we call the nurse?"

    hide head
    voice "audio/voice/02/SIZ/04/HA/ha006.ogg"
    hachiman "No, I bet it's just low blood sugar. I haven't eaten lunch after all... Say, what time is it?"

    show yukino school_uniform mid_right stare
    with dissolve
    show head yukino school_uniform face_right stare
    voice "audio/voice/02/SIZ/04/YUK/yuk001.ogg"
    yukino "School's already over. I'd guess it's just about 4 PM right now."

    hide head
    voice "audio/voice/02/SIZ/04/HA/ha007.ogg"
    hachiman "Just how long did I sleep for? There's a whole bunch of work I need to get done..."

    voice "audio/voice/02/SIZ/04/HA/ha008.ogg"
    hachiman "Alright, I'm gonna head to the club room."

    show yui school_uniform mid_center pout
    with dissolve
    show head yui school_uniform face_center pout
    voice "audio/voice/02/SIZ/04/YUI/yui003.ogg"
    yui "Eh? Are you serious, Hikki? Shouldn't you go home?"

    hide head
    voice "audio/voice/02/SIZ/04/HA/ha009.ogg"
    hachiman "No, I got a lot of work piled up, so I can't really afford to."

    show yukino school_uniform mid_center sad
    with dissolve
    show head yukino school_uniform face_center sad
    voice "audio/voice/02/SIZ/04/YUK/yuk002.ogg"
    yukino "Hah. What a dolt. Do you even realize what your face looks like?"

    hide head
    voice "audio/voice/02/SIZ/04/HA/ha010.ogg"
    hachiman "Are you really gonna criticize my looks right now?"

    show yukino school_uniform mid_center frown
    with dissolve
    show head yukino school_uniform face_center frown
    voice "audio/voice/02/SIZ/04/YUK/yuk003.ogg"
    yukino "It's not about looks... Just have a look for yourself."

    show head yui school_uniform face_center pout
    voice "audio/voice/02/SIZ/04/YUI/yui004.ogg"
    yui "Here, it's a mirror."

    hide head
    window auto hide Dissolve(0.5)
    pause 0.8
    scene bg infirmary day at kan_cam(1.5, 13.33, 260)
    with Dissolve(0.4)
    hide head
    pause 0.5
    voice "audio/voice/02/SIZ/04/HA/ha011.ogg"
    hachiman "Right, thanks. Woah..."

    show head yukino school_uniform face_right happy
    voice "audio/voice/02/SIZ/04/YUK/yuk004.ogg"
    yukino "You see? You have the complexion of a corpse right now."

    hide head
    voice "audio/voice/02/SIZ/04/HA/ha012.ogg"
    hachiman "I actually do... Without any make up, I feel like I'd get Hollywood calling me to star in a zombie movie looking like this."

    hide head
    window auto hide Dissolve(0.5)
    pause 1.7
    scene bg infirmary day
    show yukino school_uniform mid_right frown at kan_ch01_stand(552) zorder 3
    show yui school_uniform mid_center surprised at kan_ch01_stand(1368) zorder 2
    with Dissolve(0.4)
    show head yui school_uniform face_center surprised
    voice "audio/voice/02/SIZ/04/YUI/yui005.ogg"
    yui "Eh? If you're playing a zombie, how would you star in a zombie movie?"

    show head yukino school_uniform face_right frown
    voice "audio/voice/02/SIZ/04/YUK/yuk005.ogg"
    yukino "I don't think that's what you should be quipping about..."

    show yukino school_uniform mid_right stare
    with dissolve
    show head yukino school_uniform face_right stare
    voice "audio/voice/02/SIZ/04/YUK/yuk006.ogg"
    yukino "Hikigaya-kun. Go home today and rest. You'd only be a bother if you keep working looking like that and collapse again."

    hide head
    voice "audio/voice/02/SIZ/04/HA/ha013.ogg"
    hachiman "I can't, what with where we're at right now, progress-wise. I'll go to my classroom and take my bag, so you two go ahead to the club room and..."

    show yui school_uniform mid_center angry
    with dissolve
    show head yui school_uniform face_center angry
    voice "audio/voice/02/SIZ/04/YUI/yui006.ogg"
    yui "Yeah. I don't want to."

    hide head
    voice "audio/voice/02/SIZ/04/HA/ha014.ogg"
    hachiman "Eh?"

    show yui school_uniform mid_center annoyed
    with dissolve
    show head yui school_uniform face_center annoyed
    voice "audio/voice/02/SIZ/04/YUI/yui007.ogg"
    yui "No, we can't."

    hide head
    voice "audio/voice/02/SIZ/04/HA/ha015.ogg"
    hachiman "You can't?"

    show yui school_uniform mid_center frown
    with dissolve
    show head yui school_uniform face_center frown
    voice "audio/voice/02/SIZ/04/YUI/yui008.ogg"
    yui "「…………」"

    hide head
    voice "audio/voice/02/SIZ/04/HA/ha016.ogg"
    hachiman "Hold on, Yuigahama..."

    hachiman "(It's no good. I feel like I won't get anywhere with half-assed excuses.)"

    show yukino school_uniform mid_center stare
    with dissolve
    show head yukino school_uniform face_center stare
    voice "audio/voice/02/SIZ/04/YUK/yuk007.ogg"
    yukino "It's only natural Yuigahama-san would feel this way. Your behavior recently has been a painful sight. You've been working at home everyday too, haven't you?"

    hide head
    voice "audio/voice/02/SIZ/04/HA/ha017.ogg"
    hachiman "Eh? How did you know?"

    show yukino school_uniform mid_center pout
    with dissolve
    show head yukino school_uniform face_center pout
    voice "audio/voice/02/SIZ/04/YUK/yuk008.ogg"
    yukino "Komachi-san told me."

    hide head
    voice "audio/voice/02/SIZ/04/HA/ha018.ogg"
    hachiman "She blew the whistle on me?"

    show head yukino school_uniform face_center pout
    voice "audio/voice/02/SIZ/04/YUK/yuk009.ogg"
    yukino "Are you feeling like telling us what's going on now? You must have a good reason to work yourself to collapsing."

    hide head
    voice "audio/voice/02/SIZ/04/HA/ha019.ogg"
    hachiman "I don't. If you actually think of my power as a corporate drone, just by inertia I'd do 200 hours of overtime every year and make it a societal issue."

    show yui school_uniform mid_center pout
    with dissolve
    show head yui school_uniform face_center pout
    voice "audio/voice/02/SIZ/04/YUI/yui009.ogg"
    yui "I feel like you'd just nonchalantly quit before that ever becomes a problem..."

    show yukino school_uniform mid_right pout
    with dissolve
    show head yukino school_uniform face_right pout
    voice "audio/voice/02/SIZ/04/YUK/yuk010.ogg"
    yukino "True. I fully trust in your ability to behave in a slimy fashion."

    hide head
    voice "audio/voice/02/SIZ/04/HA/ha020.ogg"
    hachiman "That's the worst type of trust to have in someone..."

    show yukino school_uniform mid_right happy
    with dissolve
    show head yukino school_uniform face_right happy
    voice "audio/voice/02/SIZ/04/YUK/yuk011.ogg"
    yukino "So, what will it be?"

    hide head
    voice "audio/voice/02/SIZ/04/HA/ha021.ogg"
    hachiman "Like I said, it's not like there's something particular..."

    show yui school_uniform mid_left annoyed
    with dissolve
    show head yui school_uniform face_left annoyed
    voice "audio/voice/02/SIZ/04/YUI/yui010.ogg"
    yui "You're lying."

    hide head
    voice "audio/voice/02/SIZ/04/HA/ha022.ogg"
    hachiman "...What?"

    show yui school_uniform mid_left angry
    with dissolve
    show head yui school_uniform face_left angry
    voice "audio/voice/02/SIZ/04/YUI/yui011.ogg"
    yui "You're lying, Hikki."

    voice "audio/voice/02/SIZ/04/YUI/yui012.ogg"
    yui "I know you are. We saw you. We watched all of it. How you pushed yourself when you didn't have to."

    hide head
    voice "audio/voice/02/SIZ/04/HA/ha023.ogg"
    hachiman "「…………」"

    show yui school_uniform mid_left sad
    with dissolve
    show head yui school_uniform face_left sad
    voice "audio/voice/02/SIZ/04/YUI/yui013.ogg"
    yui "Come on. Hikki..."

    hide head
    window auto hide Dissolve(0.5)
    pause 0.5
    scene bg sky day
    with Dissolve(0.5)
    hide head
    pause 0.3
    "I knew full well how to give a smart answer."

    "\"The Service Club is at stake, so of course I'm gonna take this seriously.\""

    "I could just say that. A public face. An easy excuse."

    "But I knew I wouldn't be able to convince these two with a cheap excuse like that."

    "With that said though, I don't have the right to speak the truth."

    "They both don't know that Hiratsuka-sensei is going away. I have no right to expose what Hiratsuka-sensei told me in secret to other people."

    hide head
    window auto hide Dissolve(0.5)
    pause 0.5
    scene bg infirmary day at kan_cam(1.5, 13.33, 260)
    with Dissolve(0.5)
    pause 0.3
    "...No, that's just another excuse."

    "Words are always imperfect. No matter how accurately you try to portray what you're feeling, dishonesty will always follow suite."

    "I don't trust myself to convey the truth."

    "That person will leave us soon. I don't know how I'm supposed to send someone off. I have no idea how I'm supposed to wave goodbye."

    "So of all the cases we've handled, I want this one to go without a hitch. I want that person that's worried about our future to at least leave with peace of mind."

    "No, maybe even that is an--"

    hide head
    window auto hide Dissolve(0.5)
    pause 2.0
    scene bg infirmary day
    show yukino school_uniform mid_right stare at kan_ch01_stand(552) zorder 3
    show yui school_uniform mid_left sad at kan_ch01_stand(1368) zorder 2
    with Dissolve(0.4)
    show head yukino school_uniform face_right stare
    voice "audio/voice/02/SIZ/04/YUK/yuk012.ogg"
    yukino "Hikigaya-kun. As long as you don't tell us anything, we can't understand what's happening."

    $ kan_face_at(6.5, "yukino mid_center stare")
    voice "audio/voice/02/SIZ/04/YUK/yuk013.ogg"
    show yukino speaking
    yukino "So I'll just speak the truth based on what I {i}do{/i} know. Hikigaya-kun. You'll fail."
    show yukino -speaking

    hide head
    voice "audio/voice/02/SIZ/04/HA/ha024.ogg"
    hachiman "......!"

    show head yukino school_uniform face_center stare
    voice "audio/voice/02/SIZ/04/YUK/yuk014.ogg"
    show yukino speaking
    yukino "Even if you continue to push your limits, things won't change for the better."
    show yukino -speaking

    hide head
    voice "audio/voice/02/SIZ/04/HA/ha025.ogg"
    hachiman "Well..."

    show yukino school_uniform mid_center happy
    with dissolve
    show head yukino school_uniform face_center happy
    voice "audio/voice/02/SIZ/04/YUK/yuk015.ogg"
    yukino "Yes, that's right. I'm sure you understand. So what we're asking about what is what's going to happen from now on."

    hide head
    window auto hide Dissolve(0.5)
    scene black
    with Dissolve(0.5)
    pause 0.8
    scene black
    with None
    hide head
    "What should Hikigaya Hachiman do?"

    "That question that wasn't said, but was asked made me think again."

    "If I go on like this, I'll crumble. No, I actually already have. That I can't deal with this situation on my own is already a forgone conclusion."

    "In the end, that's where {i}I'm{/i} at. Dragging other people into that is..."

    hide head
    window auto hide Dissolve(0.5)
    scene white
    with Dissolve(0.3)
    pause 1.1
    scene ev hiratsuka_night_view b
    show flashback zorder 4
    with Dissolve(0.5)
    voice "audio/voice/02/SIZ/04/SIZ/siz000.ogg"
    hiratsuka "Hikigaya, if it's you, I believe everything will be alright."

    voice "audio/voice/02/SIZ/04/SIZ/siz001.ogg"
    hiratsuka "Because as far as I'm concerned, you're the best student."

    hide head
    window auto hide Dissolve(0.5)
    scene white
    with Dissolve(0.3)
    pause 1.2
    scene bg infirmary day at kan_cam(1.5, 13.33, 260)
    with Dissolve(0.5)
    "I realized this is the fork in the road."

    "Will I be able to meet her expectations? Will I be able wave goodbye to her: These are the questions I have to answer right here, right now."

    "If I'm really the best student as far as she's concerned, then..."

    "At a time like this, what would Hiratsuka-sensei do?"

    hide head
    window auto hide Dissolve(0.5)
    pause 0.2
    scene white
    with Dissolve(0.3)
    pause 1.1
    scene ev hiratsuka_night_view b
    show flashback zorder 4
    with Dissolve(0.5)
    voice "audio/voice/02/SIZ/04/SIZ/siz002.ogg"
    hiratsuka "Being unfair is an adult's privilege."

    hide head
    window auto hide Dissolve(0.5)
    scene white
    with Dissolve(0.3)
    pause 1.2
    scene bg infirmary day at kan_cam(1.5, 13.33, 260)
    with Dissolve(0.5)
    hachiman "(Being unfair... is an adult's...?)"

    "I rack my brain. There's nothing else I can do. So I rack my brain some more."

    "As my thoughts kept spinning, they lost any ability to be conveyed into words and turned into a shapeless waste of energy."

    "Think, think, think, think. The answer I came up with was--"

    hide head
    window auto hide Dissolve(0.5)
    pause 1.8
    scene bg infirmary day
    show yukino school_uniform mid_right stare at kan_ch01_stand(552) zorder 3
    show yui school_uniform mid_center sad at kan_ch01_stand(1368) zorder 2
    with Dissolve(0.4)
    pause 0.1
    voice "audio/voice/02/SIZ/04/HA/ha026.ogg"
    hachiman "...Alright."

    show head yui school_uniform face_center sad
    voice "audio/voice/02/SIZ/04/YUI/yui014.ogg"
    yui "Hikki..."

    hide head
    voice "audio/voice/02/SIZ/04/HA/ha027.ogg"
    hachiman "But I can't say everything. It's not that I won't, I can't. There's a reason I can't. This is as much as I can say now."

    show head yukino school_uniform face_right stare
    voice "audio/voice/02/SIZ/04/YUK/yuk016.ogg"
    yukino "That's fine. Go on."

    hide head
    voice "audio/voice/02/SIZ/04/HA/ha028.ogg"
    hachiman "I have to make this event a success at any cost. No matter what. So only this time, I won't do it my way--"

    voice "audio/voice/02/SIZ/04/HA/ha029.ogg"
    hachiman "Please. Yukinoshita. Yuigahama. Help me without knowing anything."

    hachiman "(I know it's peak selfishness to ask something like this, but...)"

    play music "audio/bgm/bgm29_service_club_awaits_requests_loop.ogg"
    show yukino school_uniform mid_center pout
    show yui school_uniform mid_center vhappy
    with dissolve
    show head yukino school_uniform face_center pout
    voice "audio/voice/02/SIZ/04/YUK/yuk017.ogg"
    yukino "Sure, alright."

    hide head
    voice "audio/voice/02/SIZ/04/HA/ha030.ogg"
    hachiman "Eh?"

    show yui school_uniform mid_center happy
    with dissolve
    show head yui school_uniform face_center happy
    voice "audio/voice/02/SIZ/04/YUI/yui015.ogg"
    yui "Okay. So where should we start?"

    hide head
    voice "audio/voice/02/SIZ/04/HA/ha031.ogg"
    hachiman "「…………」"

    show yukino school_uniform mid_center frown
    with dissolve
    show head yukino school_uniform face_center frown
    voice "audio/voice/02/SIZ/04/YUK/yuk018.ogg"
    yukino "What are you all stumped for?"

    hide head
    voice "audio/voice/02/SIZ/04/HA/ha032.ogg"
    hachiman "No, it's just... I didn't expect a no-hesitation answer. Are you sure? Like, seriously? I realize it's a very unreasonable ask, so... have you thought it through?"

    show head yui school_uniform face_center happy
    voice "audio/voice/02/SIZ/04/YUI/yui016.ogg"
    yui "Eh? What's there to think about?"

    hide head
    voice "audio/voice/02/SIZ/04/HA/ha033.ogg"
    hachiman "...What?"

    show yui school_uniform mid_left happy
    with dissolve
    show head yui school_uniform face_left happy
    voice "audio/voice/02/SIZ/04/YUI/yui017.ogg"
    yui "I don't care why you need my help. Even without a reason, I still want to help you, Hikki."

    show yui school_uniform mid_left vhappy
    with dissolve
    show head yui school_uniform face_left vhappy
    voice "audio/voice/02/SIZ/04/YUI/yui018.ogg"
    yui "Right, Yukinon?"

    show yukino school_uniform mid_center unimpressed
    with dissolve
    show head yukino school_uniform face_center unimpressed
    voice "audio/voice/02/SIZ/04/YUK/yuk019.ogg"
    yukino "Well, I guess you could say that."

    show yukino school_uniform mid_right pout
    with dissolve
    show head yukino school_uniform face_right pout
    voice "audio/voice/02/SIZ/04/YUK/yuk020.ogg"
    yukino "Anyhow, since we've agreed to help, we won't hold back."

    show yui school_uniform mid_center vhappy
    with dissolve
    show head yui school_uniform face_center vhappy
    voice "audio/voice/02/SIZ/04/YUI/yui019.ogg"
    yui "Yeah! I won't either!"

    hide head
    voice "audio/voice/02/SIZ/04/HA/ha034.ogg"
    hachiman "「…………」"

    show yui school_uniform mid_center pout
    with dissolve
    show head yui school_uniform face_center pout
    voice "audio/voice/02/SIZ/04/YUI/yui020.ogg"
    yui "Huh? Are you crying, Hikki?"

    show yukino school_uniform mid_right frown
    with dissolve
    show head yukino school_uniform face_right frown
    voice "audio/voice/02/SIZ/04/YUK/yuk021.ogg"
    yukino "My, who would've thought you could know human emotion?"

    hide head
    voice "audio/voice/02/SIZ/04/HA/ha035.ogg"
    hachiman "Idiots, I'm not crying! Something huge just went into my eye..."

    show head yukino school_uniform face_right frown
    voice "audio/voice/02/SIZ/04/YUK/yuk022.ogg"
    yukino "That was the most cliche excuse I've ever heard..."

    hide head
    voice "audio/voice/02/SIZ/04/HA/ha036.ogg"
    hachiman "Shut up, who cares? Sometimes truth is more cliche than novels... Anyway, forget that, I'm sorry. Really."

    show yukino school_uniform mid_center pout
    with dissolve
    show head yukino school_uniform face_center pout
    voice "audio/voice/02/SIZ/04/YUK/yuk023.ogg"
    yukino "You don't have to apologize. We're already in it together."

    show yukino school_uniform mid_center stare
    with dissolve
    show head yukino school_uniform face_center stare
    voice "audio/voice/02/SIZ/04/YUK/yuk024.ogg"
    yukino "If we succeed, it's thanks to everyone and if we somehow fail, we all bare the burden. That's the principle."

    voice "audio/voice/02/SIZ/04/YUK/yuk025.ogg"
    yukino "Whatever may happen, I won't allow bearing things yourself. Don't forget that."

    show yui school_uniform mid_center frown
    with dissolve
    show head yui school_uniform face_center frown
    voice "audio/voice/02/SIZ/04/YUI/yui021.ogg"
    yui "Right, right! Besides, you could've just asked us to help from the beginning."

    hide head
    voice "audio/voice/02/SIZ/04/HA/ha037.ogg"
    hachiman "「…………」"

    hachiman "(I see. It was that simple.)"

    hachiman "(Sensei said she believed in me for a reason. So I shouldn't be apologizing, I should...)"

    voice "audio/voice/02/SIZ/04/HA/ha038.ogg"
    hachiman "Yukinoshita, Yuigahama."

    show yukino school_uniform mid_right pout
    with dissolve
    show head yukino school_uniform face_right pout
    voice "audio/voice/02/SIZ/04/YUK/yuk026.ogg"
    yukino "What?"

    show yui school_uniform mid_center happy
    with dissolve
    show head yui school_uniform face_center happy
    voice "audio/voice/02/SIZ/04/YUI/yui022.ogg"
    yui "Hm?"

    hide head
    voice "audio/voice/02/SIZ/04/HA/ha039.ogg"
    hachiman "Thank you."

    show yukino school_uniform mid_right vhappy
    show yui school_uniform mid_center vhappy
    with dissolve
    voice "audio/voice/02/SIZ/04/MX/mx000.ogg"
    "Both" "「…………」\n「…………」"

    show yui school_uniform mid_center happy
    with dissolve
    show head yui school_uniform face_center happy
    voice "audio/voice/02/SIZ/04/YUI/yui024.ogg"
    yui "You're welcome."

    show yukino school_uniform mid_center pout
    with dissolve
    show head yukino school_uniform face_center pout
    voice "audio/voice/02/SIZ/04/YUK/yuk028.ogg"
    yukino "Nevermind all that, we have to start working right away. We won't have much time to spare in the next few days."

    show yui school_uniform mid_left vhappy
    with dissolve
    show head yui school_uniform face_left vhappy
    voice "audio/voice/02/SIZ/04/YUI/yui025.ogg"
    yui "Alright, then let's do our best and make this Valentine's day festival a success!"

    show yukino school_uniform mid_center avoid
    with dissolve
    hide head
    voice "audio/voice/02/SIZ/04/MX/mx001.ogg"
    "Both" "「…………」\n「…………」"

    hide head
    window auto hide Dissolve(0.5)
    pause 1.5
    scene bg infirmary day at kan_cam(1.5, 386.7, 220)
    show yui school_uniform near_center surprised at kan_ch01_stand(960) zorder 3
    with burst_open
    show head yui school_uniform face_center surprised
    voice "audio/voice/02/SIZ/04/YUI/yui026.ogg"
    yui "N-Nobody followed up!?"

    hide head
    voice "audio/voice/02/SIZ/04/HA/ha041.ogg"
    hachiman "It just didn't feel right."

    show yui school_uniform near_center pout
    with dissolve
    show head yui school_uniform face_center pout
    voice "audio/voice/02/SIZ/04/YUI/yui027.ogg"
    yui "I'm getting burnt!?"

    hide head
    window auto hide Dissolve(0.5)
    scene black
    with Dissolve(0.5)
    pause 1.8
    scene bg school_hallway day
    show hiratsuka school_uniform mid_left happy at kan_ch01_stand(960) zorder 3
    with Dissolve(0.5)
    show head hiratsuka school_uniform face_left happy
    voice "audio/voice/02/SIZ/04/SIZ/siz003.ogg"
    hiratsuka "「…………」"

    hide head
    hide head
    window auto hide Dissolve(0.5)
    play sound "audio/sfx/steps/se00_34_walking_long_2.ogg"
    hide hiratsuka
    with Dissolve(0.5)
    pause 2.3
    stop sound fadeout 0.6
    stop music fadeout 1.0
    scene black
    with Dissolve(0.6)
    pause 2.6
    return
