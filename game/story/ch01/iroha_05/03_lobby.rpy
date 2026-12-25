label ch01_iroha_05_lobby:
    scene black
    with Dissolve(0.5)
    pause 3.6
    scene bg food_court day
    show iroha coat mid_center happy at kan_ch01_stand(960) zorder 3
    show yukino coat mid_center pout at kan_ch01_stand(426) zorder 2
    show yui coat mid_left happy at kan_ch01_stand(1494) zorder 1
    with Dissolve(0.5)
    show head yui coat face_left happy
    voice "audio/voice/01/IRO/05/YUI/yui005.ogg"
    yui "Ah, he came out! Hey!"

    show head yukino coat face_center pout
    voice "audio/voice/01/IRO/05/YUK/yuk005.ogg"
    yukino "So you were with Hayama-kun and the others after all."

    show iroha coat mid_center vhappy
    with dissolve
    show head iroha coat face_center vhappy
    voice "audio/voice/01/IRO/05/IR/ir006.ogg"
    iroha "Hayama-senpai~!"

    show head hayama winter_coat face_center happy
    voice "audio/voice/01/IRO/05/HYA/hy015.ogg"
    hayama "Hey, Iroha."

    hide head
    voice "audio/voice/01/IRO/05/HA/ha033.ogg"
    hachiman "「……」"

    hachiman "(Changed, huh? Really? She looks like the same old \"We Love Hayama\" Isshiki Iroha. I'm so used to seeing this, it's actually rather calming.)"

    hachiman "(I guess just taking Hayama's words at face value is pointless. I should stop overthinking Isshiki.)"

    scene bg food_court day at kan_cam(1.5, 613.3, 193.3)
    show yumiko coat mid_center frown at kan_ch01_stand(552) zorder 3
    show ebina coat mid_center pout at kan_ch01_stand(1368) zorder 2
    with dissolve
    show head ebina coat face_center pout
    voice "audio/voice/01/IRO/05/EB/eb000.ogg"
    ebina "Ah, Hikitani-kun threw such a passionate gaze at Hayama-kun...! Could it be the plot with Hayama-kun thickened in the stone sauna!"

    show yumiko coat mid_center unimpressed
    show ebina coat mid_left worried
    with dissolve
    show head ebina coat face_left worried
    voice "audio/voice/01/IRO/05/EB/eb001.ogg"
    ebina "They couldn't hold their excitement as they saw each other covered in sweat... Fufu!"

    scene bg sky night
    with dissolve
    hide head
    hachiman "(And I should stop looking at Hayama...)"

    return
