label ch01_iroha_04_cruise:
    scene black
    with Dissolve(1.0)
    voice "audio/voice/01/IRO/04/FEM/xx14001.ogg"
    "Boat staff" "Thank you for boarding our ship today. We'll leave the pier momentarily and start our cruise around the Tokyo Gulf."

    voice "audio/voice/01/IRO/04/FEM/xx14002.ogg"
    "Boat staff" "This cruise will take about an hour and you'll be able to experience a night-time view of the shared industrial region of Chiba and Tokyo. Please enjoy your trip."

    pause 1.0
    play music "audio/bgm/bgm57_iroha_incalculably_cute_loop.ogg"
    scene bg harbor_night night
    with Dissolve(1.0)
    "Since it's getting late, I told Yukinoshita and Yuigahama they can go home before me and Isshiki boarded the ship."

    show iroha coat mid_left happy at kan_ch01_stand(960) zorder 3
    with dissolve
    show head iroha coat face_left happy
    voice "audio/voice/01/IRO/04/IR/ir020.ogg"
    iroha "Woah, so this is how cruises go. The ship is surprisingly small. It looks pretty run-down too."

    hide head
    voice "audio/voice/01/IRO/04/HA/ha012.ogg"
    hachiman "Don't go around saying that... It's pretty rude considering they let us on board."

    show iroha coat mid_left annoyed
    with dissolve
    show head iroha coat face_left annoyed
    voice "audio/voice/01/IRO/04/IR/ir021.ogg"
    iroha "How am I supposed to not talk about it? I thought this cruise would be on one of those majestic ships you see in movies and dramas."

    hide head
    voice "audio/voice/01/IRO/04/HA/ha013.ogg"
    hachiman "Well, it's not like I don't get that... Those giant ships are made for crossing wide seas and oceans like the Pacific. They wouldn't be able to rotate around in the Tokyo Gulf."

    voice "audio/voice/01/IRO/04/HA/ha014.ogg"
    hachiman "And having a medium sized ship or a smaller one would make small adjustments easier and you wouldn't need to worry about bumping into land, right? I wouldn't know though."

    show iroha coat mid_left happy
    with dissolve
    show head iroha coat face_left happy
    voice "audio/voice/01/IRO/04/IR/ir022.ogg"
    iroha "Right... I guess that's what it is?"

    play sound "audio/sfx/random/se10_316_boat_horn.ogg"
    show iroha coat mid_left surprised
    with dissolve
    hide head
    voice "audio/voice/01/IRO/04/HA/ha015.ogg"
    hachiman "Woah... We're on the sea, so it figures the ship would sway a bit. It's dangerous, so we'd better hurry up and sit down."

    stop sound
    show iroha coat mid_left happy
    with dissolve
    show head iroha coat face_left happy
    voice "audio/voice/01/IRO/04/IR/ir023.ogg"
    iroha "Roger that."

    scene bg harbor_night night at kan_cam(1.5, 13.33, 126.7)
    with dissolve
    hide head
    "As we were feeling the small waves sway the boat under our feet, we sat on a bench at one of the terraces."

    show iroha coat mid_center vhappy at kan_ch01_stand(960) zorder 3
    with dissolve
    show head iroha coat face_center vhappy
    voice "audio/voice/01/IRO/04/IR/ir024.ogg"
    iroha "This is exciting, isn't it, senpai?"

    hide head
    voice "audio/voice/01/IRO/04/HA/ha016.ogg"
    hachiman "Yeah, my heart's pounding. My pulse is so high, I might just start breakdancing."

    show iroha coat mid_center annoyed
    with dissolve
    show head iroha coat face_center annoyed
    voice "audio/voice/01/IRO/04/IR/ir025.ogg"
    iroha "Forget your heart, what am I supposed to do if you just start dancing? Seriously, don't do that, okay? I won't help you if you fall overboard."

    show iroha coat mid_center happy
    with dissolve
    show head iroha coat face_center happy
    voice "audio/voice/01/IRO/04/IR/ir026.ogg"
    iroha "But it's rare to see you that excited, senpai. Is it because of that \"guys romanticize cruises\" thing?"

    hide head
    voice "audio/voice/01/IRO/04/HA/ha017.ogg"
    hachiman "Yeah. I mean weren't you pretty excited yourself just now?"

    show head iroha coat face_center happy
    voice "audio/voice/01/IRO/04/IR/ir027.ogg"
    iroha "I feel like there's a fine line between the romanticization guys do you spoke about and the romantic aspect of a night cruise girls think about. Looking at how you're acting just drives it home."

    hide head
    voice "audio/voice/01/IRO/04/HA/ha018.ogg"
    hachiman "Well, seeing things in a different way when presented with the same scene is pretty common."

    show iroha coat mid_left happy
    with dissolve
    show head iroha coat face_left happy
    voice "audio/voice/01/IRO/04/IR/ir028.ogg"
    iroha "That's true."

    hide head
    hachiman "(In reality, the glow of the industrial area means a lot of people worked their asses off. It's not exactly romantic when you think about it... I really don't wanna work...)"

    show head iroha coat face_left happy
    voice "audio/voice/01/IRO/04/IR/ir029.ogg"
    iroha "Well, leaving that aside, I think a night-time view of the industrial complex is a great pick for a date course. So you {i}can{/i} do it if you want, senpai."

    voice "audio/voice/01/IRO/04/IR/ir030.ogg"
    iroha "Bringing a girl somewhere she'd have a hard time going to herself could be pretty high in points, you know?"

    hide head
    voice "audio/voice/01/IRO/04/HA/ha019.ogg"
    hachiman "I see. I'm delighted you like it."

    play sound "audio/sfx/vehicle/se06_310_ship_horn.ogg"
    show iroha coat mid_left vhappy
    with dissolve
    show head iroha coat face_left vhappy
    voice "audio/voice/01/IRO/04/IR/ir031.ogg"
    iroha "Ah, we set sail!"

    play ambient "audio/sfx/vehicle/se06_311_ship_engine.ogg" noloop
    hide head
    "The cruise ship slowly started moving. We gradually picked up speed, signaling we had moved away from land."

    voice "audio/voice/01/IRO/04/HA/ha020.ogg"
    hachiman "Woah, I imagined a slower pace when someone says cruising, but this is way faster than I expected! Actually..."

    show iroha coat mid_center unimpressed
    with dissolve
    show head iroha coat face_center unimpressed
    voice "audio/voice/01/IRO/04/IR/ir032.ogg"
    iroha "So cold! It's so cold! Senpai!!"

    stop sound
    stop ambient
    scene bg harbor_night night
    with dissolve
    hide head
    "Yeah. What surprised me the most wasn't the speed. It was the cold. Looking at it objectively, we're on a high speed cruise in the winter season. There's no way it wasn't going to be cold."

    "The fierce sea breeze mercilessly hit my cheeks and before long, my whole body went stiff. I didn't plan this far, so the cold caught me completely off guard."

    "And there was Isshiki, who was similarly shaking like a leaf, cuddling next to me as if I were a shield."

    scene bg harbor_night night at kan_cam(1.5, 13.33, 126.7)
    show iroha coat near_center unimpressed at kan_ch01_stand(960) zorder 3
    with dissolve
    voice "audio/voice/01/IRO/04/HA/ha021.ogg"
    hachiman "Hey? Can you not use me as a shield against the wind?"

    show head iroha coat face_center unimpressed
    voice "audio/voice/01/IRO/04/IR/ir033.ogg"
    iroha "It can't be helped! If I don't do this, I wouldn't stand a chance against the cold!"

    hide head
    hachiman "(I'm still as cold as ever though? Besides, don't cling to me like that, will you!? It's kind of embarrassing!)"

    voice "audio/voice/01/IRO/04/HA/ha022.ogg"
    hachiman "Alright, alright. I'll go buy something warm to drink, so wait here."

    show iroha coat near_left unimpressed
    with dissolve
    show head iroha coat face_left unimpressed
    voice "audio/voice/01/IRO/04/IR/ir034.ogg"
    iroha "Ah! Don't go away! The wind will hit me! Please take responsibility, senpai! This is negative in points!"

    play sound "audio/sfx/interactions/se01_77_clothes_rustle.ogg"
    scene black
    with Dissolve(0.5)
    pause 2.5
    scene bg harbor_night night at kan_cam(1.5, 13.33, 126.7)
    show iroha coat mid_center sad at kan_ch01_stand(960) zorder 3
    with Dissolve(0.5)
    hide head
    voice "audio/voice/01/IRO/04/HA/ha023.ogg"
    hachiman "Sorry, they weren't selling anything but coffee. They lent me a blanket too."

    show head iroha coat face_center sad
    voice "audio/voice/01/IRO/04/IR/ir035.ogg"
    iroha "At this point, if it's warm, I'll take it."

    hide head
    "I was ready for a barrage of complaints, but it looks like she doesn't have any spare energy."

    "Isshiki stayed silent, placed the blanket over her lap and wrapped her hands around the bottle I gave her."

    "She didn't drink it right away. Instead, she used it as a pocket heater and warmed her body. She placed it on her stiff cheeks and a white breath escaped her lips."

    show iroha coat mid_left worried
    with dissolve
    show head iroha coat face_left worried
    voice "audio/voice/01/IRO/04/IR/ir036.ogg"
    iroha "Ah, this is what I needed. I didn't know what would happen for a moment."

    hide head
    voice "audio/voice/01/IRO/04/HA/ha024.ogg"
    hachiman "The speed mostly settled too. I think we'll be able to handle the rest."

    show iroha coat mid_left happy
    with dissolve
    show head iroha coat face_left happy
    voice "audio/voice/01/IRO/04/IR/ir037.ogg"
    iroha "Yeah... Ah! Senpai, look!"

    hide head
    voice "audio/voice/01/IRO/04/HA/ha025.ogg"
    hachiman "What?"

    scene bg harbor_night night at kan_cam(1.5, 613.3, 20)
    with dissolve
    "Where Isshiki was pointing, a huge industrial complex stood, illuminated by a countless number of white and yellow lights."

    "Inside the contrast of light and darkness, a complex network of tubes stood out."

    "At the top of towering chimneys, flare stacks let out dancing flames and steam towards the night sky. The scene really imposed itself and it almost produced a dreamlike atmosphere."

    "Seeing that up close was, to put it mildly, the highlight of the cruise, and for a moment, it completely captivated us."

    scene bg harbor_night night at kan_cam(1.5, 13.33, 126.7)
    show iroha coat mid_center surprised at kan_ch01_stand(960) zorder 3
    with dissolve
    show head iroha coat face_center surprised
    voice "audio/voice/01/IRO/04/IR/ir038.ogg"
    iroha "Amazing..."

    hide head
    voice "audio/voice/01/IRO/04/HA/ha026.ogg"
    hachiman "Yeah... this is incredible."

    show head iroha coat face_center surprised
    voice "audio/voice/01/IRO/04/IR/ir039.ogg"
    iroha "Even though seeing it from afar in the daytime it looks like nothing much... At night, it has such a presence."

    show iroha coat mid_center worried
    with dissolve
    show head iroha coat face_center worried
    voice "audio/voice/01/IRO/04/IR/ir040.ogg"
    iroha "Like someone I know..."

    hide head
    voice "audio/voice/01/IRO/04/HA/ha027.ogg"
    hachiman "Hm? What was that? The wind's too strong, I can't hear you. Speak from the stomach, okay?"

    show iroha coat mid_left worried
    with dissolve
    show head iroha coat face_left worried
    voice "audio/voice/01/IRO/04/IR/ir041.ogg"
    iroha "It's nothing."

    show iroha coat mid_left happy
    with dissolve
    show head iroha coat face_left happy
    voice "audio/voice/01/IRO/04/IR/ir042.ogg"
    iroha "Anyway, seeing something this pretty from up close feels kind of rewarding."

    voice "audio/voice/01/IRO/04/IR/ir043.ogg"
    iroha "I was interested in the night-time industrial view, but I honestly didn't feel like I had to see it at any cost."

    show iroha coat mid_center happy
    with dissolve
    show head iroha coat face_center happy
    voice "audio/voice/01/IRO/04/IR/ir044.ogg"
    iroha "But I'm glad I came in-between those two."

    hide head
    voice "audio/voice/01/IRO/04/HA/ha028.ogg"
    hachiman "Yeah, about that, uh... Thanks."

    "When we were deciding who would go on the cruise, it looked like Isshiki volunteered because she just couldn't stand by and watch."

    show head iroha coat face_center happy
    voice "audio/voice/01/IRO/04/IR/ir045.ogg"
    iroha "Be thankful, okay? It became that awkward because you're a fence-sitting loser, senpai."

    hide head
    voice "audio/voice/01/IRO/04/HA/ha029.ogg"
    hachiman "Loser? Come on..."

    show iroha coat mid_center pout
    with dissolve
    show head iroha coat face_center pout
    voice "audio/voice/01/IRO/04/IR/ir046.ogg"
    iroha "It's the truth, isn't it? I'll say it now, but that kind of indecisiveness when dealing with girls is the fastest way to get them to hate you. Please be careful in the future!"

    hide head
    voice "audio/voice/01/IRO/04/HA/ha030.ogg"
    hachiman "R-Right... Sorry, I guess?"

    show iroha coat mid_center annoyed
    with dissolve
    show head iroha coat face_center annoyed
    voice "audio/voice/01/IRO/04/IR/ir047.ogg"
    iroha "Honestly. It's troublesome for everyone involved..."

    hide head
    voice "audio/voice/01/IRO/04/HA/ha031.ogg"
    hachiman "Yes, I'm sorry..."

    scene white
    with Dissolve(0.5)
    pause 3.2
    scene bg shop_exterior evening
    show yukino coat mid_left frown at kan_ch01_stand(552) zorder 3
    show yui coat mid_right pout at kan_ch01_stand(1368) zorder 2
    show flashback zorder 4
    with Dissolve(0.5)
    "The atmosphere Isshiki is sighing about is a product of a lot of complications at the Service Club."

    "I vaguely noticed that the situation between us three isn't great. However, I hesitated in saying it."

    "If I put it into words, it becomes defined. And because of that, the thing all three of us are striving to keep as is might change."

    "I know we'd have to sort this out eventually, but... I'm still trying to find the best course of action."

    scene white
    with Dissolve(0.5)
    pause 2.2
    scene bg harbor_night night at kan_cam(1.5, 13.33, 180)
    show iroha coat mid_center annoyed at kan_ch01_stand(960) zorder 3
    with Dissolve(0.5)
    hachiman "(She's been paying attention to our problem. I'm no match for her...)"

    voice "audio/voice/01/IRO/04/HA/ha032.ogg"
    hachiman "You're a surprisingly good person."

    show iroha coat mid_left annoyed
    with dissolve
    show head iroha coat face_left annoyed
    voice "audio/voice/01/IRO/04/IR/ir048.ogg"
    iroha "Eh? W-What's this all of a sudden!? What are you getting swept in the mood and saying gross things for!? That was creepy!"

    hide head
    voice "audio/voice/01/IRO/04/HA/ha033.ogg"
    hachiman "Eh... And all I did was praise you a little..."

    show iroha coat mid_left sad
    with dissolve
    show head iroha coat face_left sad
    voice "audio/voice/01/IRO/04/IR/ir049.ogg"
    iroha "Well, I do understand how all of you feel though. It's comfortable."

    show iroha coat mid_left frown
    with dissolve
    show head iroha coat face_left frown
    voice "audio/voice/01/IRO/04/IR/ir050.ogg"
    iroha "However, senpai. If you continue down this road, you don't know when it'll end, do you?"

    hide head
    voice "audio/voice/01/IRO/04/HA/ha034.ogg"
    hachiman "Don't scare me..."

    show iroha coat mid_left sad
    with dissolve
    show head iroha coat face_left sad
    voice "audio/voice/01/IRO/04/IR/ir051.ogg"
    iroha "I can tell it's an iffy situation just by looking at you three. It's like you're all carrying a pipe bomb with the fuse lit. And yet, you all refuse to let go of the bomb."

    voice "audio/voice/01/IRO/04/IR/ir052.ogg"
    iroha "Imagine how I feel watching that. It's terrible for my heart."

    hide head
    "She's not touching on anything vital, but I completely understand what Isshiki is saying."

    "Isshiki might have a better grasp on us than we do on ourselves."

    voice "audio/voice/01/IRO/04/HA/ha035.ogg"
    hachiman "Well... I'll work something out."

    show iroha coat mid_center annoyed
    with dissolve
    show head iroha coat face_center annoyed
    voice "audio/voice/01/IRO/04/IR/ir053.ogg"
    iroha "When you say that, senpai, your credibility goes to zero... It's on the same level as \"I'll do it later\" and \"I'll go if I feel like it\"."

    hide head
    hachiman "(She understands me too well...)"

    "In reality, I just wanted to say I'll do something, but I don't actually see any way to deal with the situation right now."

    "I don't have anything I can say back to Isshiki."

    show iroha coat mid_center sad
    with dissolve
    show head iroha coat face_center sad
    voice "audio/voice/01/IRO/04/IR/ir054.ogg"
    iroha "Hah, it can't be helped. Since it's come to this, let's pull an ace."

    hide head
    voice "audio/voice/01/IRO/04/HA/ha036.ogg"
    hachiman "What do you mean by ace?"

    show iroha coat near_center blush
    with dissolve
    show head iroha coat face_center blush
    voice "audio/voice/01/IRO/04/IR/ir055.ogg"
    iroha "Senpai...?"

    hide head
    voice "audio/voice/01/IRO/04/HA/ha037.ogg"
    hachiman "Eh... Wa--Wait, what?"

    play music "audio/bgm/bgm18_thinking_it_over_loop.ogg"
    show head iroha coat face_center blush
    voice "audio/voice/01/IRO/04/IR/ir056.ogg"
    iroha "Since way back, senpai, I've always..."

    hide head
    voice "audio/voice/01/IRO/04/HA/ha038.ogg"
    hachiman "What? What!? H-Hey!"

    show iroha coat near_center vhappy
    with dissolve
    show head iroha coat face_center vhappy
    voice "audio/voice/01/IRO/04/IR/ir057.ogg"
    iroha "Thought you were reliable!"

    hide head
    voice "audio/voice/01/IRO/04/HA/ha039.ogg"
    hachiman "...What?"

    play music "audio/bgm/bgm57_iroha_incalculably_cute_loop.ogg"
    show iroha coat mid_left happy
    with dissolve
    show head iroha coat face_left happy
    voice "audio/voice/01/IRO/04/IR/ir058.ogg"
    iroha "Yeah, something like this."

    hide head
    voice "audio/voice/01/IRO/04/HA/ha040.ogg"
    hachiman "Say what?"

    show iroha coat mid_left frown
    with dissolve
    show head iroha coat face_left frown
    voice "audio/voice/01/IRO/04/IR/ir059.ogg"
    iroha "Like I did just now, I'll play the kouhai that adores her senpai from now on."

    hide head
    voice "audio/voice/01/IRO/04/HA/ha041.ogg"
    hachiman "Right..."

    show iroha coat mid_center frown
    with dissolve
    show head iroha coat face_center frown
    voice "audio/voice/01/IRO/04/IR/ir060.ogg"
    iroha "So please play the senpai that dotes on his kouhai."

    hide head
    voice "audio/voice/01/IRO/04/HA/ha042.ogg"
    hachiman "Oh?"

    show iroha coat mid_center happy
    with dissolve
    show head iroha coat face_center happy
    voice "audio/voice/01/IRO/04/IR/ir061.ogg"
    iroha "Like that, the relationship between all three of the Service Club members will be maintained."

    hide head
    voice "audio/voice/01/IRO/04/HA/ha043.ogg"
    hachiman "Uh-huh, right, I don't get it at all. Can you explain a bit more?"

    show iroha coat mid_center annoyed
    with dissolve
    show head iroha coat face_center annoyed
    voice "audio/voice/01/IRO/04/IR/ir062.ogg"
    iroha "Like I said! If we do what I said, we'd appear as more-than-friends-less-than-lovers. A mock couple if you like."

    voice "audio/voice/01/IRO/04/IR/ir063.ogg"
    iroha "If we establish that kind of relationship, both Yuikinoshita-senpai and Yuigahama-senpai will back off."

    hide head
    voice "audio/voice/01/IRO/04/HA/ha044.ogg"
    hachiman "「…………！」"

    show iroha coat mid_right happy
    with dissolve
    show head iroha coat face_right happy
    voice "audio/voice/01/IRO/04/IR/ir064.ogg"
    iroha "My existence will become a way to keep both of them in check. Like that, the relationship between you three will reach a stalemate... Basically, we'll be able to shoot for a status quo situation."

    hide head
    voice "audio/voice/01/IRO/04/HA/ha045.ogg"
    hachiman "Like a plan for the three kingdoms type of thing? Woah, you're genius. Are you Liang's descendant?"

    show iroha coat mid_right sad
    with dissolve
    show head iroha coat face_right sad
    voice "audio/voice/01/IRO/04/IR/ir065.ogg"
    iroha "Right, I don't really know what you're talking about and I think you've got it all wrong, but something like that."

    show iroha coat mid_right annoyed
    with dissolve
    show head iroha coat face_right annoyed
    voice "audio/voice/01/IRO/04/IR/ir066.ogg"
    iroha "Ah. I'm repeating myself, but we're a \"mock couple\" and nothing more! I haven't given up on Hayama-senpai, so we can't date."

    hide head
    "I was flabbergasted at Isshiki's proposal."

    "There's no mistaking this is a wicked path. It's a dirty and cunning trick."

    "But it honestly felt like because it was so underhanded, it could actually keep the relationship status quo at the Service Club."

    "And I've already dirtied my hands with underhanded tricks. No point in being upright now."

    "However, Isshiki's not like me."

    voice "audio/voice/01/IRO/04/HA/ha046.ogg"
    hachiman "I understand what you're trying to say, and I actually think it's not a bad idea."

    voice "audio/voice/01/IRO/04/HA/ha047.ogg"
    hachiman "However, there's no reason to make you go that far..."

    "Can I really have Isshiki dirty her hands like this? I realized the troubles that came with that, but..."

    show iroha coat mid_center frown
    with dissolve
    show head iroha coat face_center frown
    voice "audio/voice/01/IRO/04/IR/ir067.ogg"
    iroha "There is a reason for me to go that far."

    hide head
    voice "audio/voice/01/IRO/04/HA/ha048.ogg"
    hachiman "「……」"

    play music "audio/bgm/bgm62_savoring_this_joy_loop.ogg"
    show head iroha coat face_center frown
    voice "audio/voice/01/IRO/04/IR/ir068.ogg"
    iroha "I said it before, didn't I? That I'd hate it if the Service Club disappeared."

    voice "audio/voice/01/IRO/04/IR/ir069.ogg"
    iroha "And simply put, it's not the Service Club activities or the clubroom that I'll be missing."

    voice "audio/voice/01/IRO/04/IR/ir070.ogg"
    iroha "I don't want to lose the three members of the Service Club."

    hide head
    voice "audio/voice/01/IRO/04/HA/ha049.ogg"
    hachiman "............!"

    scene white
    with Dissolve(0.5)
    pause 3.5
    scene bg clubroom day
    show yukino school_uniform mid_center pout at kan_ch01_stand(552) zorder 2
    show yui school_uniform mid_center happy at kan_ch01_stand(1368) zorder 1
    show flashback zorder 4
    with Dissolve(0.5)
    "The Service Club problem should be resolved by Yukinoshita, Yuigahama and I. Having a third person interfere isn't desirable."

    show iroha school_uniform mid_center happy at kan_ch01_stand(960) zorder 3
    show yukino school_uniform mid_center pout at kan_ch01_stand(426)
    show yui school_uniform mid_center happy at kan_ch01_stand(1494)
    with dissolve
    "That's what I thought, but if it's Isshiki, she {i}does{/i} have a reason to butt in."

    "And that's because, just like me, she wants to protect the \"three members of the Service Club\"."

    "Then--"

    scene white
    with Dissolve(0.5)
    pause 2.2
    scene bg harbor_night night at kan_cam(1.5, 13.33, 180)
    show iroha coat mid_center surprised at kan_ch01_stand(960) zorder 3
    with Dissolve(0.5)
    show head iroha coat face_center surprised
    voice "audio/voice/01/IRO/04/IR/ir071.ogg"
    iroha "Senpai?"

    hide head
    voice "audio/voice/01/IRO/04/HA/ha050.ogg"
    hachiman "Yeah. Alright. I'm counting on you then."

    "I shook hands with this little devil."

    show iroha coat mid_center happy
    with dissolve
    show head iroha coat face_center happy
    voice "audio/voice/01/IRO/04/IR/ir072.ogg"
    iroha "Yes. Understood. Our contract is sealed."

    hide head
    voice "audio/voice/01/IRO/04/HA/ha051.ogg"
    hachiman "Contract, huh... This agreement really is a contract. We're partners in crime."

    show iroha coat mid_left vhappy
    with dissolve
    show head iroha coat face_left vhappy
    voice "audio/voice/01/IRO/04/IR/ir073.ogg"
    iroha "I see. Partners in crime... That sounds kind of exciting."

    hide head
    "As she said this, Isshiki smiled an alluring smile. I realized I was captivated and a sense of vague fear ran through me."

    voice "audio/voice/01/IRO/04/HA/ha052.ogg"
    hachiman "Wait a second. Did I jump the gun?"

    show iroha coat mid_left annoyed
    with dissolve
    show head iroha coat face_left annoyed
    voice "audio/voice/01/IRO/04/IR/ir074.ogg"
    iroha "What do you mean \"jump the gun\"? I'll let you know, there's no washing your hands clean clause on this contract."

    hide head
    voice "audio/voice/01/IRO/04/HA/ha053.ogg"
    hachiman "Consumer Affairs would be after me if I tried."

    show iroha coat mid_center happy
    with dissolve
    show head iroha coat face_center happy
    voice "audio/voice/01/IRO/04/IR/ir075.ogg"
    iroha "So this is a bit soon, but let me try a yearning kouhai's approach, senpai."

    hide head
    voice "audio/voice/01/IRO/04/HA/ha054.ogg"
    hachiman "Eh? Wait, shouldn't you do that in front of them? It's a measure to keep them in check, isn't it?"

    show head iroha coat face_center happy
    voice "audio/voice/01/IRO/04/IR/ir076.ogg"
    iroha "That's true, but if we don't practice, you'd definitely make it look unnatural when it counts."

    hide head
    hachiman "(She really gets me~ I can't say anything back~)"

    voice "audio/voice/01/IRO/04/HA/ha055.ogg"
    hachiman "What are you thinking of doing?"

    play sound "audio/sfx/interactions/se01_12_item_hand_over.ogg"
    show iroha coat mid_center happy
    with dissolve
    show head iroha coat face_center happy
    $ kan_face_at(2.3, "iroha near_center vhappy")
    voice "audio/voice/01/IRO/04/IR/ir077.ogg"
    iroha "About that... There!"

    scene ev iroha_selfie a
    with dissolve
    hide head
    voice "audio/voice/01/IRO/04/HA/ha056.ogg"
    hachiman "Wa-- Hey..."

    voice "audio/voice/01/IRO/04/IR/ir078.ogg"
    iroha "Let's take a picture!"

    voice "audio/voice/01/IRO/04/HA/ha057.ogg"
    hachiman "A picture? Oh, for the article?"

    voice "audio/voice/01/IRO/04/IR/ir079.ogg"
    iroha "We'll take some for that after! We're taking a commemoration photo now! A selfie! Please be aware of at least that much when I link hands with you."

    voice "audio/voice/01/IRO/04/HA/ha058.ogg"
    hachiman "R-Right..."

    scene ev iroha_selfie b
    with dissolve
    voice "audio/voice/01/IRO/04/IR/ir080.ogg"
    iroha "Come on, senpai, you're not in the shot, so come closer."

    voice "audio/voice/01/IRO/04/HA/ha059.ogg"
    hachiman "Mm......"

    voice "audio/voice/01/IRO/04/IR/ir081.ogg"
    iroha "Drop down. Face closer. And please make a proper smile."

    hachiman "(I'm catching a nice smell and I'm getting looks from around us! I can't calm down!)"

    voice "audio/voice/01/IRO/04/IR/ir082.ogg"
    iroha "From now on, I'll be playing the kouhai that's yearning for you, senpai, so please get used to at least this much."

    voice "audio/voice/01/IRO/04/HA/ha060.ogg"
    hachiman "This much? We're supposed to act like more-than-friends-less-than-lovers, right? Isn't this coming on too strong?"

    voice "audio/voice/01/IRO/04/IR/ir083.ogg"
    iroha "It is, but with that said, if we don't make it abundantly clear, it won't be effective."

    voice "audio/voice/01/IRO/04/HA/ha061.ogg"
    hachiman "I-Is that right?"

    voice "audio/voice/01/IRO/04/IR/ir084.ogg"
    iroha "It is. Alright, here I go."

    "After announcing so, I was really embarrassed and looked to the side."

    "And there was Isshiki's side profile... Maybe it was because of the light from the industrial complex, or maybe it was something else, but Isshiki's cheeks seemed somewhat rose in color."

    play sound "audio/sfx/tech/se03_303_camera_focus_beep.ogg"
    with Fade(0.05, 0.0, 0.15, color="#fff")
    pause 0.7
    show ev iroha_selfie b at kan_cam_pan(1.0, 0, 0, 1.2, 293.3, 6.67, 0.53)
    pause 0.6
    voice "audio/voice/01/IRO/04/IR/ir085.ogg"
    iroha "Senpai. Your face looks crazy."

    voice "audio/voice/01/IRO/04/HA/ha062.ogg"
    hachiman "Leave me alone."

    stop music fadeout 0.5
    scene white
    with Dissolve(1.0)
    pause 2.1
    play music "audio/bgm/bgm17_unusually_lively_loop.ogg"
    scene bg harbor_night night
    show iroha coat mid_center happy at kan_ch01_stand(960) zorder 3
    with Dissolve(1.0)
    show head iroha coat face_center happy
    voice "audio/voice/01/IRO/04/IR/ir086.ogg"
    iroha "Ha~h, and we're back."

    hide head
    voice "audio/voice/01/IRO/04/HA/ha063.ogg"
    hachiman "We're finally back. It was too cold. I thought I would die. Ah, I'm so tired."

    show iroha coat mid_center annoyed
    with dissolve
    show head iroha coat face_center annoyed
    voice "audio/voice/01/IRO/04/IR/ir087.ogg"
    iroha "Aren't you a bit too honest about being tired? Senpai, can you not enjoy the afterglow a bit more? That type of attitude is unattractive."

    hide head
    voice "audio/voice/01/IRO/04/HA/ha064.ogg"
    hachiman "Don't bug me about it. Forget that, give me your hand, Isshiki."

    "Isshiki looked dubiously at my hand."

    show iroha coat mid_left annoyed
    with dissolve
    show head iroha coat face_left annoyed
    voice "audio/voice/01/IRO/04/IR/ir088.ogg"
    iroha "Your hand? Huh? Why? You want me to take your hand? Isn't the girl supposed to do that?"

    hide head
    voice "audio/voice/01/IRO/04/HA/ha065.ogg"
    hachiman "Why... I'm the one that's lower, right? I don't mind either way though... Wait, forget that. The boat's rocking back and forth as you're stepping out, so it's dangerous."

    show iroha coat mid_left surprised
    with dissolve
    show head iroha coat face_left surprised
    voice "audio/voice/01/IRO/04/IR/ir089.ogg"
    iroha "Eh? Ah, was that it?"

    show iroha coat mid_center worried
    with dissolve
    show head iroha coat face_center worried
    voice "audio/voice/01/IRO/04/IR/ir090.ogg"
    iroha "T-Then, I'll go ahead..."

    hide head
    voice "audio/voice/01/IRO/04/HA/ha066.ogg"
    hachiman "Alright."

    show iroha coat near_left blush
    with dissolve
    show head iroha coat face_left blush
    voice "audio/voice/01/IRO/04/IR/ir091.ogg"
    iroha "Um, senpai..."

    hide head
    voice "audio/voice/01/IRO/04/HA/ha067.ogg"
    hachiman "Hm?"

    show head iroha coat face_left blush
    voice "audio/voice/01/IRO/04/IR/ir092.ogg"
    iroha "Your hand is pretty big..."

    hide head
    voice "audio/voice/01/IRO/04/HA/ha068.ogg"
    hachiman "You think? Every other hand is pretty much this size."

    show head iroha coat face_left blush
    voice "audio/voice/01/IRO/04/IR/ir093.ogg"
    iroha "「…………」"

    hide head
    voice "audio/voice/01/IRO/04/HA/ha069.ogg"
    hachiman "I'll pull you a bit. There."

    return
