label ch03:
    call ch03_common_01 from _call_ch03_common_01
    call ch03_common_02 from _call_ch03_common_02
    return


label ending_yui:
    call ch03_common_02_yui from _call_ch03_common_02_yui
    call ch03_yui_01 from _call_ch03_yui_01
    call ch03_yui_02 from _call_ch03_yui_02
    call ch03_yui_03 from _call_ch03_yui_03
    # the last three seconds of the file are the rip group's own credits
    $ renpy.movie_cutscene("movies/movie_ed_yui.webm", delay=110.0)
    scene black
    with Dissolve(2.0)
    return


label ending_iroha:
    call ch03_common_02_iroha from _call_ch03_common_02_iroha
    call ch03_iroha_01 from _call_ch03_iroha_01
    call ch03_iroha_02 from _call_ch03_iroha_02
    call ch03_iroha_03 from _call_ch03_iroha_03
    # the rest of the file is the rip group's own credits
    $ renpy.movie_cutscene("movies/movie_ed_iro.webm", delay=87.5)
    scene black
    with Dissolve(2.0)
    return
