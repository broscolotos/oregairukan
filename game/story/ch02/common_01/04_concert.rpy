label ch02_common_01_concert:
    play music "audio/bgm/bgm61_whoever_has_fun_wins_loop.ogg"
    play sound "audio/sfx/doors/se04_307_club_door_open.ogg"
    play sound "audio/sfx/interactions/se01_316_pen_click.ogg"
    scene bg clubroom day
    show yukino school_uniform mid_center pout at kan_ch01_stand(960) zorder 3
    with dissolve
    voice "audio/voice/02/CMM/01/HA/ha015.ogg"
    hachiman "「万人受けするし、商工会議所の人らが求めてるのもまぁこんなところだろうな」"

    show yukino school_uniform mid_left stare
    with dissolve
    show head yukino school_uniform face_left stare
    voice "audio/voice/02/CMM/01/YUK/yuk008.ogg"
    yukino "「ええ、そうよね。……けれど意外だわ。比企谷くんはもっとひねったアイデアを選ぶかと思った。人間性がひねくれているから」"

    hide head
    voice "audio/voice/02/CMM/01/HA/ha016.ogg"
    hachiman "「ひと言余計なんだよなぁ……」"

    show yukino school_uniform mid_left vhappy
    with dissolve
    show head yukino school_uniform face_left vhappy
    voice "audio/voice/02/CMM/01/YUK/yuk009.ogg"
    yukino "「冗談よ」"

    hide head
    return
