label ch03:
    call ch03_common_01 from _call_ch03_common_01
    call ch03_common_02 from _call_ch03_common_02
    return


label ending_yukino:
    call ch03_common_02_yukino from _call_ch03_common_02_yukino
    call ch03_yukino_01 from _call_ch03_yukino_01
    call ch03_yukino_02 from _call_ch03_yukino_02
    call ch03_yukino_03 from _call_ch03_yukino_03
    # the rest of the file is the rip group's own credits
    $ renpy.movie_cutscene("movies/movie_ed_yuk.webm", delay=117.0)
    scene black
    with Dissolve(2.0)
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


label ending_hiratsuka:
    call ch03_common_02_hiratsuka from _call_ch03_common_02_hiratsuka
    call ch03_hiratsuka_01 from _call_ch03_hiratsuka_01
    call ch03_hiratsuka_02 from _call_ch03_hiratsuka_02
    call ch03_hiratsuka_03 from _call_ch03_hiratsuka_03
    call ch03_hiratsuka_04 from _call_ch03_hiratsuka_04
    # the rest of the file is the rip group's own credits
    $ renpy.movie_cutscene("movies/movie_ed_siz.webm", delay=83.5)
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


label ending_saki:
    call ch03_common_02_saki from _call_ch03_common_02_saki
    call ch03_saki_01 from _call_ch03_saki_01
    call ch03_saki_02 from _call_ch03_saki_02
    # the rest of the file is the rip group's own credits
    $ renpy.movie_cutscene("movies/movie_ed_sak.webm", delay=87.4)
    scene black
    with Dissolve(2.0)
    return
