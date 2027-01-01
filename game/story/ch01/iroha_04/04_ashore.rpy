label ch01_iroha_04_ashore:
    play sound "audio/sfx/random/se10_306_waves_gentle.ogg"
    scene black
    with Dissolve(1.0)
    stop sound fadeout 0.5
    pause 2.6
    scene bg shop_exterior night
    show iroha coat near_center happy at kan_ch01_stand(960) zorder 3
    with Dissolve(1.0)
    show head iroha coat face_center happy
    voice "audio/voice/01/IRO/04/IR/ir094.ogg"
    iroha "Thank you. Stepping back on the ground really is reassuring."

    hide head
    voice "audio/voice/01/IRO/04/HA/ha070.ogg"
    hachiman "You can say that again. I feel thankful for solid land."

    show head yui coat face_right happy
    voice "audio/voice/01/IRO/04/YUI/yui018.ogg"
    yui "Ah, welcome back~"

    show iroha coat near_center happy at kan_ch01_stand(1680)
    show yui coat mid_center happy at kan_ch01_stand(240) zorder 2
    show yukino coat mid_center pout at kan_ch01_stand(720) zorder 1
    with dissolve
    show head yukino coat face_center pout
    voice "audio/voice/01/IRO/04/YUK/yuk015.ogg"
    yukino "You took your time."

    show head iroha coat face_center happy
    voice "audio/voice/01/IRO/04/IR/ir095.ogg"
    iroha "You two waited for us?"

    hide head
    voice "audio/voice/01/IRO/04/HA/ha071.ogg"
    hachiman "You didn't go home ahead of us?"

    show yui coat mid_right happy
    with dissolve
    show head yui coat face_right happy
    $ kan_face_at(10.7, "yui pout")
    voice "audio/voice/01/IRO/04/YUI/yui019.ogg"
    yui "Yeah. It didn't feel right to leave it all to you two, and there was a big park where me and Yukinon went so we gathered a bit of material and... came back..."

    show yukino coat mid_center sly
    with dissolve
    show head yukino coat face_center sly
    voice "audio/voice/01/IRO/04/YUK/yuk016.ogg"
    yukino "It looks like you thoroughly enjoyed your boat date."

    show iroha coat near_center vhappy
    with dissolve
    hide head
    "Yuigahama and Yukinoshita marvelled at my hand."

    "I was holding tight onto Isshiki's dainty hand."

    hide iroha
    with dissolve
    voice "audio/voice/01/IRO/04/HA/ha072.ogg"
    hachiman "Ah, no, this is just... Uh..."

    "Flustered, I let go of Isshiki's hand, but it was too late."

    scene bg shop_exterior night at kan_cam(1.5, 13.33, 180)
    show yui coat mid_center pout at kan_ch01_stand(552) zorder 3
    show yukino coat mid_center sly at kan_ch01_stand(1368) zorder 2
    with dissolve
    show head yukino coat face_center sly
    voice "audio/voice/01/IRO/04/YUK/yuk017.ogg"
    yukino "Could you tell us how your material gathering went? In detail."

    show head yui coat face_center pout
    voice "audio/voice/01/IRO/04/YUI/yui020.ogg"
    yui "Ah, I think I want you to tell me too..."

    hide head
    "Both of their eyes, full of suspicion, condemned me."

    hachiman "(This is bad! I need help!)"

    voice "audio/voice/01/IRO/04/HA/ha073.ogg"
    hachiman "I mean, in detail... We properly gathered material, took pictures of the industrial complex and it was honestly a lot colder than I expected. Right, Isshiki?"

    hachiman "(I'm counting on you, my partner in crime. Get me out of this pickle!)"

    scene bg shop_exterior night at kan_cam(1.5, 613.3, 220)
    show iroha coat mid_center worried at kan_ch01_stand(960) zorder 3
    with dissolve
    show head iroha coat face_center worried
    voice "audio/voice/01/IRO/04/IR/ir096.ogg"
    iroha "That's right. It was honestly really cold."

    show iroha coat mid_center blush
    with dissolve
    show head iroha coat face_center blush
    voice "audio/voice/01/IRO/04/IR/ir097.ogg"
    iroha "So senpai... can you warm me up?"

    hide head
    voice "audio/voice/01/IRO/04/MX/mx002.ogg"
    "Both" "「！？」\n「！？」"

    "Isshiki Iroha... I already regretted my contract with this sly and stubborn little devil."

    stop music fadeout 1.0
    scene black
    with Dissolve(0.5)
    pause 1.5
    return
