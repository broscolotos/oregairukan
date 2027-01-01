label ch02_yui_02_cooking_room:
    play sound "audio/sfx/vehicle/se06_316_train_pass_by.ogg"
    scene black
    with dissolve
    pause 1.5
    stop sound fadeout 0.5
    scene bg school_hallway evening
    with dissolve
    play sound "audio/sfx/doors/se04_307_club_door_open.ogg"
    pause 1.5
    scene bg cooking_room evening
    show yui school_uniform mid_center vhappy at kan_ch01_stand(960) zorder 3
    with Fade(0.5, 2.3, 0.5)
    show head yui school_uniform face_center vhappy
    voice "audio/voice/02/YUI/02/YUI/yui000.ogg"
    yui "Ah, Hikki! Welcome back!"

    hide head
    voice "audio/voice/02/YUI/02/HA/ha001.ogg"
    hachiman "Sorry I'm late."

    show yukino school_uniform mid_center pout at kan_ch01_stand(426) zorder 2
    show iroha school_uniform mid_left happy at kan_ch01_stand(1494) zorder 1
    with dissolve
    show head yukino school_uniform face_center pout
    voice "audio/voice/02/YUI/02/YUK/yuk000.ogg"
    yukino "We don't mind. We asked you to do this after all."

    show iroha school_uniform mid_center happy
    with dissolve
    show head iroha school_uniform face_center happy
    voice "audio/voice/02/YUI/02/IR/ir000.ogg"
    iroha "Oh, senpai. Did you take the receipt?"

    hide head
    voice "audio/voice/02/YUI/02/HA/ha002.ogg"
    hachiman "Yeah, here."

    play sound "audio/sfx/interactions/se01_12_item_hand_over.ogg"
    show iroha school_uniform mid_center vhappy
    with dissolve
    show head iroha school_uniform face_center vhappy
    voice "audio/voice/02/YUI/02/IR/ir001.ogg"
    iroha "Thank you~ I will reimburse all the things you had to buy for me."

    stop sound
    hide head
    voice "audio/voice/02/YUI/02/HA/ha003.ogg"
    hachiman "Thanks."

    show yukino school_uniform mid_right pout
    with dissolve
    show head yukino school_uniform face_right pout
    voice "audio/voice/02/YUI/02/YUK/yuk001.ogg"
    yukino "Then let's move on to cooking right away. Hikigaya-kun, the ingredients."

    hide head
    voice "audio/voice/02/YUI/02/HA/ha004.ogg"
    hachiman "Righto."

    play sound "audio/sfx/interactions/se01_10_paper_bag_rustle.ogg"
    scene bg cooking_room evening at kan_cam(1.5, 106.7, 260)
    with dissolve
    show head iroha school_uniform face_center happy
    voice "audio/voice/02/YUI/02/IR/ir002.ogg"
    iroha "Let's see.... For every chocolate, we need whipped cream, milk, eggs, sugar, pancake mix..."

    stop sound
    show head yukino school_uniform face_right pout
    voice "audio/voice/02/YUI/02/YUK/yuk002.ogg"
    yukino "We have pretty much everything we need."

    hide head
    voice "audio/voice/02/YUI/02/HA/ha005.ogg"
    hachiman "I just bought whatever you told me. Say, there was a whole bunch of other stuff on the list too..."

    show yui school_uniform mid_left vhappy at kan_ch01_stand(960) zorder 3
    with dissolve
    show head yui school_uniform face_left vhappy
    voice "audio/voice/02/YUI/02/YUI/yui001.ogg"
    yui "Oh~ Caramel, nuts and dried fruits! There's a whole bunch of other things!"

    hide head
    voice "audio/voice/02/YUI/02/HA/ha006.ogg"
    hachiman "...I mean, obviously? Like, I bought them because they were on the list. What, are you going to put them in the chocolate?"

    scene bg cooking_room evening
    show yukino school_uniform mid_right pout at kan_ch01_stand(552) zorder 3
    show iroha school_uniform mid_left happy at kan_ch01_stand(1368) zorder 2
    with dissolve
    show head iroha school_uniform face_left happy
    voice "audio/voice/02/YUI/02/IR/ir003.ogg"
    iroha "They're for making classy sweets. They can change the taste or make the chocolate more visually appealing."

    hide head
    voice "audio/voice/02/YUI/02/HA/ha007.ogg"
    hachiman "Hm. So fine detailing and all that."

    show yukino school_uniform mid_center pout
    with dissolve
    show head yukino school_uniform face_center pout
    voice "audio/voice/02/YUI/02/YUK/yuk003.ogg"
    yukino "Yes. If I can, I want to keep Yuigahama away from any type of creatively charged detailing, but..."

    scene bg cooking_room evening at kan_cam(1.5, 106.7, 260)
    show yui school_uniform mid_right vhappy at kan_ch01_stand(960) zorder 3
    with dissolve
    show head yui school_uniform face_right vhappy
    voice "audio/voice/02/YUI/02/YUI/yui002.ogg"
    yui "What should I do~? Caramel chocolate? Chocolate with nuts sounds so good too~"

    show head yukino school_uniform face_right vhappy
    voice "audio/voice/02/YUI/02/YUK/yuk004.ogg"
    yukino "She looks like she's having a lot of fun, so... I suppose I shouldn't take that away from her."

    hide head
    hachiman "(Yukinoshita is soft on Yuigahama in some ways, huh... Her gaze is exactly like that of a mother watching over her child playing with toys.)"

    show yui school_uniform mid_right happy
    with dissolve
    show head yui school_uniform face_right happy
    voice "audio/voice/02/YUI/02/YUI/yui003.ogg"
    yui "Oh, actually, a chocolate ball onigiri with all kinds of dried fruits inside sounds fun!"

    scene bg cooking_room evening
    show yukino school_uniform mid_center concerned at kan_ch01_stand(960) zorder 3
    with dissolve
    show head yukino school_uniform face_center concerned
    voice "audio/voice/02/YUI/02/YUK/yuk005.ogg"
    yukino "...Maybe I should take that away from her after all."

    hide head
    voice "audio/voice/02/YUI/02/HA/ha008.ogg"
    hachiman "From a risk management point of view, you should eradicate the roots of an incident waiting to happen beforehand..."

    show yukino school_uniform mid_center stare
    with dissolve
    show head yukino school_uniform face_center stare
    voice "audio/voice/02/YUI/02/YUK/yuk006.ogg"
    yukino "...Hikigaya-kun. Make sure you watch her closely."

    hide head
    voice "audio/voice/02/YUI/02/HA/ha009.ogg"
    hachiman "Me? Seriously? I mean, fine, but..."

    hachiman "(I guess we really have no idea what she might create if left to her devices...)"

    scene bg cooking_room evening at kan_cam(1.5, 106.7, 260)
    show yui school_uniform mid_center vhappy at kan_ch01_stand(960) zorder 3
    with dissolve
    show head yui school_uniform face_center vhappy
    voice "audio/voice/02/YUI/02/YUI/yui004.ogg"
    yui "Yukinon! Iroha-chan! Let's make some already!"

    show yukino school_uniform mid_right pout at kan_ch01_stand(426) zorder 2
    show iroha school_uniform mid_left happy at kan_ch01_stand(1494) zorder 1
    with dissolve
    show head iroha school_uniform face_left happy
    voice "audio/voice/02/YUI/02/IR/ir004.ogg"
    iroha "Right. If it gets too late, we might even miss dinner."

    show yukino school_uniform mid_right vhappy
    with dissolve
    show head yukino school_uniform face_right vhappy
    voice "audio/voice/02/YUI/02/YUK/yuk007.ogg"
    yukino "Then Yuigahama-san, why don't you help me to start? You'll have to work by yourself on the day of, so I'll teach you how to do this."

    show yui school_uniform mid_left vhappy
    with dissolve
    show head yui school_uniform face_left vhappy
    voice "audio/voice/02/YUI/02/YUI/yui005.ogg"
    yui "Yeah, okay!"

    show iroha school_uniform mid_left vhappy
    with dissolve
    show head iroha school_uniform face_left vhappy
    voice "audio/voice/02/YUI/02/IR/ir005.ogg"
    iroha "I'm good at making sweets, so I'll just take some ingredients."

    hide iroha
    show yukino school_uniform mid_right pout at kan_ch01_stand(552) zorder 3
    show yui school_uniform mid_center happy at kan_ch01_stand(1368) zorder 2
    with dissolve
    show head yui school_uniform face_center happy
    voice "audio/voice/02/YUI/02/YUI/yui006.ogg"
    yui "What about you, Hikki?"

    hide head
    voice "audio/voice/02/YUI/02/HA/ha010.ogg"
    hachiman "I'm in charge of taste-testing."

    hachiman "(I'm actually in charge of keeping an eye on you, but...)"

    show yui school_uniform mid_center frown
    with dissolve
    show head yui school_uniform face_center frown
    voice "audio/voice/02/YUI/02/YUI/yui007.ogg"
    yui "Eh!? It's practice for the chocolate making class, so you should do it too, Hikki!"

    hide head
    voice "audio/voice/02/YUI/02/HA/ha011.ogg"
    hachiman "I mean, you have a point, but..."

    show yukino school_uniform mid_center pout
    with dissolve
    show head yukino school_uniform face_center pout
    voice "audio/voice/02/YUI/02/YUK/yuk008.ogg"
    yukino "Hikigaya-kun. We don't have time. Can you give Yuigahama-san a hand?"

    hide head
    voice "audio/voice/02/YUI/02/HA/ha012.ogg"
    hachiman "...Alright. Don't expect too much."

    show yui school_uniform mid_center vhappy
    with dissolve
    show head yui school_uniform face_center vhappy
    voice "audio/voice/02/YUI/02/YUI/yui008.ogg"
    yui "Yay! Let's all do our best!"

    hide head
    hachiman "(I'm scared...)"

    scene black
    with dissolve
    "But it looks like my fears were uncalled for."

    play music "audio/bgm/bgm61_whoever_has_fun_wins_loop.ogg"
    scene bg cooking_room evening at kan_cam(1.5, 106.7, 260)
    show yui school_uniform mid_center happy at kan_ch01_stand(960) zorder 3
    with Fade(0.0, 2.0, 0.5)
    voice "audio/voice/02/YUI/02/HA/ha013.ogg"
    hachiman "...Looking sharp, Yuigahama."

    show yui school_uniform mid_left happy
    with dissolve
    show head yui school_uniform face_left happy
    voice "audio/voice/02/YUI/02/YUI/yui009.ogg"
    yui "Oh, yeah. After Sea, I made some with mom at home."

    hide head
    voice "audio/voice/02/YUI/02/HA/ha014.ogg"
    hachiman "Yeah?"

    hachiman "(With that Gahamama, huh? Then it should be fine... Wait. Don't let your guard down, Hikigaya Hachiman. Maybe she makes good stuff at home {i}because{/i} Gahamama is there to guide her.)"

    show yui school_uniform mid_left frown
    with dissolve
    show head yui school_uniform face_left frown
    voice "audio/voice/02/YUI/02/YUI/yui010.ogg"
    yui "Come on, Hikki, don't space out! Move your hands."

    hide head
    voice "audio/voice/02/YUI/02/HA/ha015.ogg"
    hachiman "R-Right..."

    play sound "audio/sfx/random/se10_323_whisk_bowl.ogg"
    scene bg cooking_room evening
    show yui school_uniform mid_right happy at kan_ch01_stand(960) zorder 3
    with dissolve
    show head yui school_uniform face_right happy
    voice "audio/voice/02/YUI/02/YUI/yui011.ogg"
    yui "...You actually look pretty used to this yourself, Hikki."

    hide head
    voice "audio/voice/02/YUI/02/HA/ha016.ogg"
    hachiman "I guess. Until Komachi got older, I was in charge of making food. More importantly, I'm aiming to be a househusband, so cooking is an essential skill."

    stop sound
    show yui school_uniform mid_right unimpressed
    with dissolve
    show head yui school_uniform face_right unimpressed
    $ kan_face_at(3.9, "yui mid_center happy")
    voice "audio/voice/02/YUI/02/YUI/yui012.ogg"
    yui "You still haven't scraped that idea... Oh, Hikki. When you're done with that, can you help me mix mine?"

    hide head
    voice "audio/voice/02/YUI/02/HA/ha017.ogg"
    hachiman "Sure thing. I'll take over then."

    show yui school_uniform mid_center vhappy
    with dissolve
    show head yui school_uniform face_center vhappy
    voice "audio/voice/02/YUI/02/YUI/yui013.ogg"
    yui "Thanks~ I'll think of toppings."

    hide head
    voice "audio/voice/02/YUI/02/HA/ha018.ogg"
    hachiman "Alright."

    scene bg cooking_room evening at kan_cam(1.5, 106.7, 260)
    show yui school_uniform mid_left happy at kan_ch01_stand(960) zorder 3
    with dissolve
    show head yui school_uniform face_left happy
    voice "audio/voice/02/YUI/02/YUI/yui014.ogg"
    yui "Do I go with nuts? Or caramel maybe? Um... I can't really overlook the dried fruits either."

    hide head
    voice "audio/voice/02/YUI/02/HA/ha019.ogg"
    hachiman "...Well, why don't you just put in whatever you want to put in? Just make sure that when you decide, you tell me."

    show yui school_uniform mid_center happy
    with dissolve
    show head yui school_uniform face_center happy
    voice "audio/voice/02/YUI/02/YUI/yui015.ogg"
    yui "Got it. Then it's nuts."

    hide head
    voice "audio/voice/02/YUI/02/HA/ha020.ogg"
    hachiman "I mean, classic."

    show yui school_uniform mid_center vhappy
    with dissolve
    show head yui school_uniform face_center vhappy
    voice "audio/voice/02/YUI/02/YUI/yui016.ogg"
    yui "And caramel!"

    hide head
    voice "audio/voice/02/YUI/02/HA/ha021.ogg"
    hachiman "That's the best secret ingredient."

    show yui school_uniform mid_center happy
    with dissolve
    show head yui school_uniform face_center happy
    voice "audio/voice/02/YUI/02/YUI/yui017.ogg"
    yui "And finally, dried fruits."

    hide head
    voice "audio/voice/02/YUI/02/HA/ha022.ogg"
    hachiman "I bet the kids at the event would like those, so why not?"

    show head yui school_uniform face_center happy
    voice "audio/voice/02/YUI/02/YUI/yui018.ogg"
    yui "Yeah! This is a flavor harmony."

    hide head
    voice "audio/voice/02/YUI/02/HA/ha023.ogg"
    hachiman "...Eh, wait. Huh? I was legitimately ignoring you, but Gahama-san? Did you actually just put all of them in?"

    show yui school_uniform mid_center surprised
    with dissolve
    show head yui school_uniform face_center surprised
    voice "audio/voice/02/YUI/02/YUI/yui019.ogg"
    yui "Eh? Sure?"

    hide head
    voice "audio/voice/02/YUI/02/HA/ha024.ogg"
    hachiman "What do you mean \"sure\"? I think you're confusing chocolate and Jirou ramen. This is an all toppings mashup..."

    show yui school_uniform mid_right happy
    with dissolve
    show head yui school_uniform face_right happy
    voice "audio/voice/02/YUI/02/YUI/yui020.ogg"
    yui "Yeah. If you mix tasty things with tasty things, you'll get something even tastier! It makes sense!"

    hide head
    hachiman "(That way of thinking has to go...)"

    voice "audio/voice/02/YUI/02/HA/ha025.ogg"
    hachiman "Do you like rice, Yuigahama?"

    show yui school_uniform mid_center surprised
    with dissolve
    show head yui school_uniform face_center surprised
    voice "audio/voice/02/YUI/02/YUI/yui021.ogg"
    yui "Eh? Yeah. Why are you asking suddenly?"

    hide head
    voice "audio/voice/02/YUI/02/HA/ha026.ogg"
    hachiman "Just a little mental exercise. Don't worry about it. Then do you like okonomiyaki?"

    show yui school_uniform mid_center pout
    with dissolve
    show head yui school_uniform face_center pout
    voice "audio/voice/02/YUI/02/YUI/yui022.ogg"
    yui "I do..."

    hide head
    voice "audio/voice/02/YUI/02/HA/ha027.ogg"
    hachiman "Then do you feel like eating those two things together would be a good idea?"

    show yui school_uniform mid_left vhappy
    with dissolve
    show head yui school_uniform face_left vhappy
    voice "audio/voice/02/YUI/02/YUI/yui023.ogg"
    yui "I do! That'll be so good!"

    hide head
    hachiman "(Damn it! Are Yuigahama's taste buds bipolar!? I've failed in guiding her towards the light!)"

    play sound "audio/sfx/steps/se00_06_walking_toward_1_ringing.ogg"
    show yukino school_uniform mid_center pout at kan_ch01_stand(552) zorder 3
    show yui school_uniform mid_left happy at kan_ch01_stand(1368) zorder 2
    with dissolve
    show head yukino school_uniform face_center pout
    voice "audio/voice/02/YUI/02/YUK/yuk009.ogg"
    yukino "What are you two doing? You've stopped working since earlier."

    hide head
    voice "audio/voice/02/YUI/02/HA/ha028.ogg"
    hachiman "Good timing, Yukinoshita. Please teach the dangers of mixing and matching to Yuigahama."

    show yukino school_uniform mid_center concerned
    with dissolve
    show head yukino school_uniform face_center concerned
    voice "audio/voice/02/YUI/02/YUK/yuk010.ogg"
    yukino "Ah..."

    show yui school_uniform mid_center happy
    with dissolve
    show head yui school_uniform face_center happy
    voice "audio/voice/02/YUI/02/YUI/yui024.ogg"
    yui "You teach Hikki, Yukinon. That you have to eat tasty things together! That if you mix them, the happiness they bring spreads more!"

    show yukino school_uniform mid_right vhappy
    with dissolve
    show head yukino school_uniform face_right vhappy
    voice "audio/voice/02/YUI/02/YUK/yuk011.ogg"
    yukino "I will say I respect your challenging spirit, Yuigahama-san. A lot of things have been invented by chance or by challenging the status quo."

    show yui school_uniform mid_center vhappy
    with dissolve
    show head yui school_uniform face_center vhappy
    voice "audio/voice/02/YUI/02/YUI/yui025.ogg"
    yui "I know, right?"

    show yukino school_uniform mid_right stare
    with dissolve
    show head yukino school_uniform face_right stare
    voice "audio/voice/02/YUI/02/YUK/yuk012.ogg"
    yukino "But if you mix in whatever you please, it will dampen the flavor and the balance might crumble."

    show yukino school_uniform mid_right pout
    with dissolve
    show head yukino school_uniform face_right pout
    voice "audio/voice/02/YUI/02/YUK/yuk013.ogg"
    yukino "Sometimes it works out, but that's rare. Of course, I'm not saying it's bad to hope something like that would happen."

    voice "audio/voice/02/YUI/02/YUK/yuk014.ogg"
    yukino "But that doesn't have much reproducibility. Just because it's tasty sometimes, doesn't mean we'll be able to replicate the same taste on the day of the event."

    show yui school_uniform mid_left happy
    with dissolve
    show head yui school_uniform face_left happy
    voice "audio/voice/02/YUI/02/YUI/yui026.ogg"
    yui "But then if we just measure the quantities..."

    show yukino school_uniform mid_right frown
    with dissolve
    show head yukino school_uniform face_right frown
    voice "audio/voice/02/YUI/02/YUK/yuk015.ogg"
    yukino "Normally, that would work, but we don't have time. It's not realistic."

    show yui school_uniform mid_left pout
    with dissolve
    show head yui school_uniform face_left pout
    voice "audio/voice/02/YUI/02/YUI/yui027.ogg"
    yui "But, but..."

    hide head
    voice "audio/voice/02/YUI/02/HA/ha029.ogg"
    hachiman "Well, recipes are a testament to peoples' experience throughout a long time."

    show yukino school_uniform mid_center vhappy
    with dissolve
    show head yukino school_uniform face_center vhappy
    voice "audio/voice/02/YUI/02/YUK/yuk016.ogg"
    yukino "That's right. People before us have failed and recipes were created thanks to that. In other words, they are guiding us to avoid the failures they made."

    hide head
    voice "audio/voice/02/YUI/02/HA/ha030.ogg"
    hachiman "Basically, if we make it by the book, we can at least know for sure how it will taste."

    show head yukino school_uniform face_center vhappy
    voice "audio/voice/02/YUI/02/YUK/yuk017.ogg"
    yukino "We don't have time, so right now, let's stay faithful to the recipe. The people tasting the chocolate will be the visitors after all."

    show yui school_uniform mid_left sad
    with dissolve
    show head yui school_uniform face_left sad
    voice "audio/voice/02/YUI/02/YUI/yui028.ogg"
    yui "...Alright. Then I'll try and make it following the recipe..."

    show head yukino school_uniform face_center vhappy
    voice "audio/voice/02/YUI/02/YUK/yuk018.ogg"
    yukino "Yes, let's make it reliably. And Yuigahama-san."

    show yui school_uniform mid_center happy
    with dissolve
    show head yui school_uniform face_center happy
    voice "audio/voice/02/YUI/02/YUI/yui029.ogg"
    yui "Hm? What is it, Yukinon?"

    show yukino school_uniform mid_right vhappy
    with dissolve
    show head yukino school_uniform face_right vhappy
    voice "audio/voice/02/YUI/02/YUK/yuk019.ogg"
    yukino "Your technique is better than before. If you follow the recipe, I think you'll definitely make something delicious. So... do your best."

    show yui school_uniform mid_center surprised
    with dissolve
    show head yui school_uniform face_center surprised
    $ kan_face_at(2.1, "yui vhappy")
    voice "audio/voice/02/YUI/02/YUI/yui030.ogg"
    yui "Yukinon... Okay!"

    play sound "audio/sfx/steps/se00_02_walking_away_1.ogg"
    hide yukino
    show yui school_uniform mid_center happy at kan_ch01_stand(960) zorder 3
    with dissolve
    hide head
    voice "audio/voice/02/YUI/02/HA/ha031.ogg"
    hachiman "That's nice. You got the Yukinoshita seal of approval."

    show yui school_uniform mid_right vhappy
    with dissolve
    show head yui school_uniform face_right vhappy
    voice "audio/voice/02/YUI/02/YUI/yui031.ogg"
    yui "Yeah! Alright, let's do this!"

    hide head
    voice "audio/voice/02/YUI/02/HA/ha032.ogg"
    hachiman "...Well, let's take it in stride."

    show yui school_uniform mid_right happy
    with dissolve
    show head yui school_uniform face_right happy
    $ kan_face_at(3.5, "yui pout")
    voice "audio/voice/02/YUI/02/YUI/yui032.ogg"
    show yui speaking
    yui "First we need the right amount... Wait? A table spoon... I can't see one. Hikki, a table spoon was five tea spoons, right?"
    show yui -speaking

    hide head
    voice "audio/voice/02/YUI/02/HA/ha033.ogg"
    hachiman "I think that's about right... Wait, actually it's about ten, right?"

    show yukino school_uniform far_left frown at kan_ch01_stand(1620) zorder 2
    with dissolve
    show head yukino school_uniform face_left frown
    voice "audio/voice/02/YUI/02/YUK/yuk020.ogg"
    yukino "Hah... It's three."

    hide yukino
    show yui school_uniform mid_center happy
    with dissolve
    show head yui school_uniform face_center happy
    voice "audio/voice/02/YUI/02/YUI/yui033.ogg"
    yui "Oh. It says to eyeball this ingredient."

    hide head
    voice "audio/voice/02/YUI/02/HA/ha034.ogg"
    hachiman "You get to show how good your sense is."

    show yui school_uniform mid_left vhappy
    with dissolve
    show head yui school_uniform face_left vhappy
    voice "audio/voice/02/YUI/02/YUI/yui034.ogg"
    yui "Leave it to me! This should be per recipe... right?"

    show yukino school_uniform far_left annoyed at kan_ch01_stand(1620) zorder 2
    with dissolve
    show head yukino school_uniform face_left annoyed
    voice "audio/voice/02/YUI/02/YUK/yuk021.ogg"
    yukino "I'm begging you, taste it first..."

    hide yukino
    show yui school_uniform mid_center happy
    with dissolve
    show head yui school_uniform face_center happy
    voice "audio/voice/02/YUI/02/YUI/yui035.ogg"
    yui "I know~ Don't worry, Yukinon!"

    scene bg cooking_room evening
    show yukino school_uniform mid_center sad at kan_ch01_stand(960) zorder 3
    with dissolve
    show head yukino school_uniform face_center sad
    voice "audio/voice/02/YUI/02/YUK/yuk022.ogg"
    yukino "...Hikigaya-kun."

    hide head
    voice "audio/voice/02/YUI/02/HA/ha035.ogg"
    hachiman "R-Right... I'm looking."

    show yukino school_uniform mid_center concerned
    with dissolve
    show head yukino school_uniform face_center concerned
    voice "audio/voice/02/YUI/02/YUK/yuk023.ogg"
    yukino "Please."

    hide head
    return
