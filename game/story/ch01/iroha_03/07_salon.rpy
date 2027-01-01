label ch01_iroha_03_salon:
    scene bg family_restaurant day
    show iroha coat mid_center surprised at kan_ch01_stand(960) zorder 3
    with dissolve
    show head iroha coat face_center surprised
    voice "audio/voice/01/IRO/03/IR/ir039.ogg"
    iroha "A beauty salon!?"

    show yukino coat mid_center unimpressed at kan_ch01_stand(426) zorder 2
    with dissolve
    show head yukino coat face_center unimpressed
    voice "audio/voice/01/IRO/03/YUK/yuk027.ogg"
    yukino "...Hah."

    show yui coat mid_center unimpressed at kan_ch01_stand(1494) zorder 1
    with dissolve
    show head yui coat face_center unimpressed
    voice "audio/voice/01/IRO/03/YUI/yui031.ogg"
    yui "Hikki..."

    hide head
    hachiman "(Wait, what's this atmosphere? Girls like salons, don't they? Don't they take every opportunity to go like \"I'm meeting someone, so I should do a bit of touch-up!\".)"

    voice "audio/voice/01/IRO/03/HA/ha042.ogg"
    hachiman "Eh? It's a no-go?"

    show iroha coat mid_center pout
    with dissolve
    show head iroha coat face_center pout
    voice "audio/voice/01/IRO/03/IR/ir040.ogg"
    iroha "Of course it is! Why should we go to a beauty salon of all places for Valentine's material!? That choice is too weird and it's off-putting!"

    hide head
    voice "audio/voice/01/IRO/03/HA/ha043.ogg"
    hachiman "The market says girls that make merry on Valentine's like sweet things and beauty salons, right?"

    show yui coat mid_center pout
    with dissolve
    show head yui coat face_center pout
    voice "audio/voice/01/IRO/03/YUI/yui032.ogg"
    yui "That's such a bias!"

    hide head
    voice "audio/voice/01/IRO/03/HA/ha044.ogg"
    hachiman "It's not like I chose it at random. This salon gets really high reviews. And the number of reviews are way more than other ones."

    show yukino coat mid_center frown
    with dissolve
    show head yukino coat face_center frown
    voice "audio/voice/01/IRO/03/YUK/yuk028.ogg"
    yukino "If that's true, it seems pretty interesting."

    hide head
    voice "audio/voice/01/IRO/03/HA/ha045.ogg"
    hachiman "Yeah. There's a lot of reviews that say that thanks to the shop's treatments, you can achieve the ideal body lines and skin and make the person you're interested in look back at you."

    show iroha coat mid_left sad
    with dissolve
    show head iroha coat face_left sad
    voice "audio/voice/01/IRO/03/IR/ir041.ogg"
    iroha "Make the person you're interested in look back...?"

    hide head
    voice "audio/voice/01/IRO/03/HA/ha046.ogg"
    hachiman "And it seems they have a Valentine's course too."

    show yui coat mid_left surprised
    with dissolve
    show head yui coat face_left surprised
    voice "audio/voice/01/IRO/03/YUI/yui033.ogg"
    yui "Valentine's course in a salon!?"

    hide head
    voice "audio/voice/01/IRO/03/HA/ha047.ogg"
    hachiman "As a couple, you can get a chocolate pack face massage and enjoy high class, chocolate afternoon tea after."

    show yui coat mid_left angry
    with dissolve
    show head yui coat face_left angry
    voice "audio/voice/01/IRO/03/YUI/yui034.ogg"
    yui "High class, chocolate afternoon tea...?"

    hide head
    voice "audio/voice/01/IRO/03/HA/ha048.ogg"
    hachiman "Love and chocolate. All the things you need for Valentine's Day are here in this salon. There's no way we {i}don't{/i} include this, right?"

    show yukino coat mid_center stare
    with dissolve
    show head yukino coat face_center stare
    voice "audio/voice/01/IRO/03/YUK/yuk029.ogg"
    yukino "No, no matter what you say, it's not appropriate for students to introduce a beauty salon. Of course it's a no-go..."

    show iroha coat mid_center happy
    with dissolve
    show head iroha coat face_center happy
    voice "audio/voice/01/IRO/03/IR/ir042.ogg"
    iroha "A beauty salon might be good!"

    show yui coat mid_left vhappy
    with dissolve
    show head yui coat face_left vhappy
    voice "audio/voice/01/IRO/03/YUI/yui035.ogg"
    yui "High class, chocolate afternoon tea sounds really like Valentine's, so I think it's a good idea!"

    show yukino coat mid_right surprised
    with dissolve
    show head yukino coat face_right surprised
    voice "audio/voice/01/IRO/03/YUK/yuk030.ogg"
    yukino "Wait, you two..."

    show iroha coat mid_center vhappy
    with dissolve
    show head iroha coat face_center vhappy
    voice "audio/voice/01/IRO/03/IR/ir043.ogg"
    iroha "Now, senpai! Where is this salon? Let's hurry up and go!"

    show yui coat mid_center happy
    with dissolve
    show head yui coat face_center happy
    voice "audio/voice/01/IRO/03/YUI/yui036.ogg"
    yui "Hikki, hurry!"

    hide head
    voice "audio/voice/01/IRO/03/HA/ha049.ogg"
    hachiman "R-Right. After we climb the stairs in the back, it should be..."

    stop music fadeout 0.4
    scene black
    with wipe_right_fast
    play sound "audio/sfx/interactions/se01_13_chair_sit.ogg"
    pause 1.7
    scene bg family_restaurant day at kan_cam(1.5, 613.3, 33.33)
    show yui coat near_right pout at kan_ch01_stand(960) zorder 3
    with wipe_right_fast
    show head yui coat face_right pout
    voice "audio/voice/01/IRO/03/YUI/yui037.ogg"
    yui "Ah, sorry!"

    stop sound
    play music "audio/bgm/bgm60_hiratsuka_wreathed_in_smoke_loop.ogg"
    scene bg family_restaurant day
    show hiratsuka coat mid_left happy at kan_ch01_stand(960) zorder 3
    with dissolve
    show head hiratsuka coat face_left happy
    $ kan_face_at(2.0, "hiratsuka surprised")
    voice "audio/voice/01/IRO/03/SIZ/siz000.ogg"
    show hiratsuka speaking
    hiratsuka "No, I'm sorry... Wait, it's you lot."
    show hiratsuka -speaking

    show head iroha coat face_center surprised
    voice "audio/voice/01/IRO/03/IR/ir044.ogg"
    iroha "Hiratsuka-sensei!?"

    show hiratsuka coat mid_center happy
    with dissolve
    show head hiratsuka coat face_center happy
    voice "audio/voice/01/IRO/03/SIZ/siz001.ogg"
    hiratsuka "You're day for gathering material was today, huh? Looks like you got right to work."

    show head yukino coat face_center pout
    voice "audio/voice/01/IRO/03/YUK/yuk031.ogg"
    yukino "Why are you here today, Hiratsuka-sensei?"

    hide head
    voice "audio/voice/01/IRO/03/HA/ha050.ogg"
    hachiman "You're coming down these steps, so..."

    show head hiratsuka coat face_center happy
    voice "audio/voice/01/IRO/03/SIZ/siz002.ogg"
    hiratsuka "Yeah, I'm actually coming back from the beauty salon."

    hide head
    voice "audio/voice/01/IRO/03/HA/ha051.ogg"
    hachiman "You go to beauty salons?"

    show hiratsuka coat mid_center unimpressed
    with dissolve
    show head hiratsuka coat face_center unimpressed
    voice "audio/voice/01/IRO/03/SIZ/siz003.ogg"
    hiratsuka "Who do you think I am? An adult woman polishing her physical appearances at a salon like this is one pastime that is only natural."

    hide head
    hachiman "(Honestly, I didn't see her doing something like this at all. I guess the age and cigarettes are saying their word, so maybe it's out of necessity? You can never catch me dead saying that out loud though!)"

    show head yui coat face_center happy
    voice "audio/voice/01/IRO/03/YUI/yui038.ogg"
    yui "Were you doing the Valentine's course in the salon?"

    show hiratsuka coat mid_left happy
    with dissolve
    show head hiratsuka coat face_left happy
    voice "audio/voice/01/IRO/03/SIZ/siz004.ogg"
    hiratsuka "Oh, you knew about it? It's a great course."

    voice "audio/voice/01/IRO/03/SIZ/siz005.ogg"
    hiratsuka "{size=-6}The coco polyphenylene's antioxidizing effect really takes strain off through the skin. It also has effect on clearing up wrinkles and blemishes apparently. The afternoon tea after the treatment was wonderful too.{/size}"

    show head yukino coat face_center frown
    voice "audio/voice/01/IRO/03/YUK/yuk032.ogg"
    yukino "I heard that was a course for couples though?"

    show hiratsuka coat mid_left pout
    with dissolve
    show head hiratsuka coat face_left pout
    voice "audio/voice/01/IRO/03/SIZ/siz006.ogg"
    hiratsuka "Gh! It was special service for me since I'm a regular customer..."

    show head yui coat face_left happy
    voice "audio/voice/01/IRO/03/YUI/yui039.ogg"
    yui "Oh? You're here so regularly you get special services?"

    show head hiratsuka coat face_left pout
    voice "audio/voice/01/IRO/03/SIZ/siz007.ogg"
    hiratsuka "Um.. Y-Yeah, you can say that."

    hide head
    hachiman "(She's not a regular, she's a heavy user...)"

    hachiman "(Say, if that's right, then could it be...)"

    scene bg family_restaurant day at kan_cam(1.5, 40, 60)
    show iroha coat near_left sad at kan_ch01_stand(960) zorder 3
    with dissolve
    show head iroha coat face_left sad
    voice "audio/voice/01/IRO/03/IR/ir045.ogg"
    iroha "The rave reviews of the salon..."

    hide head
    hachiman "(Irohasu, don't say anymore! I had the same thought, but you can't step on this landmine!)"

    scene bg family_restaurant day
    show hiratsuka coat mid_center happy at kan_ch01_stand(960) zorder 3
    with dissolve
    show head hiratsuka coat face_center happy
    voice "audio/voice/01/IRO/03/SIZ/siz008.ogg"
    hiratsuka "Well, you know... I understand you're interested in places like this, but it'd be better to start with somewhere students would hang out. I'm looking forward to seeing you write a great article."

    voice "audio/voice/01/IRO/03/SIZ/siz009.ogg"
    hiratsuka "Sorry, but I have plans after this, so I'll get going."

    hide hiratsuka
    show iroha coat mid_center sad at kan_ch01_stand(960) zorder 3
    show yukino coat mid_center annoyed at kan_ch01_stand(426) zorder 2
    show yui coat mid_center pout at kan_ch01_stand(1494) zorder 1
    with dissolve
    show head yukino coat face_center annoyed
    voice "audio/voice/01/IRO/03/YUK/yuk033.ogg"
    yukino "...And that's that, but what should we do about the material for the salon?"

    show head iroha coat face_center sad
    voice "audio/voice/01/IRO/03/IR/ir046.ogg"
    iroha "Let's stop."

    hide head
    voice "audio/voice/01/IRO/03/HA/ha052.ogg"
    hachiman "Yeah."

    return
