define KAN_OUTING_CARDS = {
    KanChoice.DESTINY_LAND: ("Destiny Land", "ch01_outing_destiny_land"),
    KanChoice.DESTINY_SEA: ("Destiny Sea", "ch01_outing_destiny_sea"),
    KanChoice.CHIBA_HARBOR: ("Chiba Ocean Side Harbor", "ch01_outing_chiba_harbor"),
    KanChoice.BOULDERING_GYM: ("Climbing Gym", "ch01_outing_bouldering_gym"),
    KanChoice.ZOO: ("Zoo", "ch01_outing_zoo"),
    KanChoice.GOURMET_SPOT: ("Gourmet Spot", "ch01_outing_gourmet_spot"),
}

label ch01:
    call ch01_common_01 from _call_ch01_common_01
    call ch01_common_02 from _call_ch01_common_02
    call ch01_common_03 from _call_ch01_common_03
    call ch01_common_04 from _call_ch01_common_04
    call ch01_common_05 from _call_ch01_common_05
    call ch01_common_06 from _call_ch01_common_06
    call ch01_common_07 from _call_ch01_common_07
    call ch01_common_08 from _call_ch01_common_08
    call expression KAN_OUTING_CARDS[kan_story_choices[KanPrompt.OUTING]][1] from ch01_after_outing
    return


label ch01_outing_destiny_sea:
    call ch01_common_08_destiny_sea from ch01_destiny_sea_after_decision
    call ch01_yui_01 from _call_ch01_yui_01
    call ch01_yui_02 from _call_ch01_yui_02
    call ch01_yui_03 from _call_ch01_yui_03
    call ch01_yui_04 from _call_ch01_yui_04
    call ch01_yui_05 from _call_ch01_yui_05
    call ch01_yui_06 from _call_ch01_yui_06
    call ch01_yui_07 from _call_ch01_yui_07
    call ch01_yui_08 from _call_ch01_yui_08
    call ch01_yui_09 from _call_ch01_yui_09
    call ch01_yui_10 from _call_ch01_yui_10
    call ch01_yui_11 from _call_ch01_yui_11
    call ch01_yui_12 from _call_ch01_yui_12
    return


label ch01_outing_chiba_harbor:
    call ch01_common_08_chiba_harbor from ch01_chiba_harbor_after_decision
    call ch01_iroha_01 from _call_ch01_iroha_01
    call ch01_iroha_02 from _call_ch01_iroha_02
    call ch01_iroha_03 from _call_ch01_iroha_03
    call ch01_iroha_04 from _call_ch01_iroha_04
    call ch01_iroha_05 from _call_ch01_iroha_05
    call ch01_iroha_06 from _call_ch01_iroha_06
    return
