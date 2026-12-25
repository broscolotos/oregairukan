label ch02:
    call ch02_common_01 from _call_ch02_common_01
    $ kan_route = kan_story_route(kan_story_choices, persistent.kan_cleared_endings)
    if kan_route == KanRoute.YUI:
        call ch02_yui_01 from _call_ch02_yui_01
        call ch02_yui_02 from _call_ch02_yui_02
        call ch02_yui_03 from _call_ch02_yui_03
        call ch02_yui_04 from _call_ch02_yui_04
        call ch02_yui_05 from _call_ch02_yui_05
        call ch02_yui_06 from _call_ch02_yui_06
        call ch02_yui_07 from _call_ch02_yui_07
        call ch02_yui_08 from _call_ch02_yui_08
        call ch02_yui_09 from _call_ch02_yui_09
        call ch02_yui_10 from _call_ch02_yui_10
        call ch02_yui_11 from _call_ch02_yui_11
        call ch02_yui_12 from _call_ch02_yui_12
    elif kan_route == KanRoute.IROHA:
        call ch02_iroha_01 from _call_ch02_iroha_01
        call ch02_iroha_02 from _call_ch02_iroha_02
        call ch02_iroha_03 from _call_ch02_iroha_03
        call ch02_iroha_04 from _call_ch02_iroha_04
        call ch02_iroha_05 from _call_ch02_iroha_05
    return
