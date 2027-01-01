label ch02_yukino_06_rest_area:
    voice "audio/voice/02/YUK/06/HA/ha014.ogg"
    hachiman "「……休憩所行って休むか」"

    show yukino school_uniform mid_right frown
    show iroha school_uniform mid_center sad
    show yui school_uniform mid_center pout
    with dissolve
    show head yui school_uniform face_center pout
    voice "audio/voice/02/YUK/06/YUI/yui021.ogg"
    yui "「ええっ！？ いろいろ見て回ろうよー！」"

    hide head
    voice "audio/voice/02/YUK/06/HA/ha015.ogg"
    hachiman "「いいか由比ヶ浜、俺はフェスを全力で楽しみたいんだ。そのためにも万全の気力と体力で臨まなきゃいけない。だから休むんだ。これは楽しむために必要なことなんだ」"

    show head iroha school_uniform face_center sad
    voice "audio/voice/02/YUK/06/IR/ir010.ogg"
    iroha "「うわっ、出た屁理屈……。単純に飽きてきただけでしょ、先輩は……」"

    show head yui school_uniform face_center pout
    $ kan_face_at(10.2, "yui mid_left angry")
    voice "audio/voice/02/YUK/06/YUI/yui022.ogg"
    show yui speaking
    yui "「うーん……ま、まぁ仕事でもいろいろと動き回ったし、1回休憩するのもありなのかな。ゆきのんはどう思う？」"
    show yui -speaking

    show yukino school_uniform mid_right pout
    with dissolve
    show head yukino school_uniform face_right pout
    voice "audio/voice/02/YUK/06/YUK/yuk008.ogg"
    yukino "「……そうね。決めるのは比企谷くんに任せたわけだし」"

    show head hiratsuka coat face_center happy
    voice "audio/voice/02/YUK/06/SIZ/siz006.ogg"
    hiratsuka "「休憩所へ行くなら、私も同伴させてもらおうかな。挨拶回りやらなんやらで、少し疲れていたところだ」"

    hide head
    hachiman "（うんうん。こんなカップルだらけのイベント、疲れちゃいますよね）"

    show yui school_uniform mid_center happy
    with dissolve
    show head yui school_uniform face_center happy
    voice "audio/voice/02/YUK/06/YUI/yui023.ogg"
    yui "「そうと決まれば、早速休憩所に向かおう！」"

    window hide
    hide head
    play sound "audio/sfx/steps/se00_11_group_walking_away_2_ringing.ogg"
    stop music fadeout 0.4
    scene black
    with wipe_left_soft
    pause 0.4
    scene bg sky day
    with wipe_left_soft
    hide head
    voice "audio/voice/02/YUK/06/HA/ha016.ogg"
    hachiman "「あー……」"

    "休憩所に置かれたベンチに座り、ひと息つく。"

    hachiman "（座ると疲れが押し寄せてくるな……。やっぱ気を張ってたんだな）"

    play music "audio/bgm/bgm17_unusually_lively_loop.ogg"
    show head yui school_uniform face_center unimpressed
    voice "audio/voice/02/YUK/06/YUI/yui024.ogg"
    yui "「ヒッキー……なんだかおじさんくさい……。なんか、パパの匂いする」"

    scene bg event_stage day
    show yui school_uniform mid_center unimpressed at kan_ch01_stand(960) zorder 3
    with dissolve
    hide head
    voice "audio/voice/02/YUK/06/HA/ha017.ogg"
    hachiman "「なんでわざわざ言い直したの？ 全然丸くなってねぇし、変にリアルで傷つくじゃねぇか。パパに優しくしてあげて？」"

    voice "audio/voice/02/YUK/06/HA/ha018.ogg"
    hachiman "「っつーか、しょうがないだろ。疲れたもんは疲れたんだから」"

    hachiman "（それに由比ヶ浜？ そういう年齢を想起させるような発言は、先生の前では控えて？ 地雷踏むかもしれないから）"

    hide yui
    show hiratsuka coat mid_center happy at kan_ch01_stand(960) zorder 3
    with dissolve
    show head hiratsuka coat face_center happy
    voice "audio/voice/02/YUK/06/SIZ/siz007.ogg"
    hiratsuka "「みんな、今日はよく頑張ったな。そのご褒美……というわけじゃないが、飲みものくらいであれば奢ってやろう」"

    show head iroha school_uniform face_center vhappy
    voice "audio/voice/02/YUK/06/IR/ir011.ogg"
    iroha "「いいんですかー？」"

    show head yui school_uniform face_center vhappy
    voice "audio/voice/02/YUK/06/YUI/yui025.ogg"
    yui "「やったー！ 平塚先生、ありがとうございます！」"

    show head yukino school_uniform face_right frown
    voice "audio/voice/02/YUK/06/YUK/yuk009.ogg"
    yukino "「そんな……活動に引率していただいただけでも十分なのに……」"

    show head hiratsuka coat face_center happy
    voice "audio/voice/02/YUK/06/SIZ/siz008.ogg"
    hiratsuka "「この程度、遠慮することはないよ、雪ノ下」"

    show head yukino school_uniform face_right pout
    voice "audio/voice/02/YUK/06/YUK/yuk010.ogg"
    yukino "「……では、お言葉に甘えて」"

    show head hiratsuka coat face_center happy
    voice "audio/voice/02/YUK/06/SIZ/siz009.ogg"
    hiratsuka "「比企谷はどうする？」"

    hide hiratsuka
    show yui school_uniform mid_center happy at kan_ch01_stand(1368) zorder 3
    show iroha school_uniform mid_center happy at kan_ch01_stand(552) zorder 2
    with dissolve
    show head yui school_uniform face_center happy
    voice "audio/voice/02/YUK/06/YUI/yui026.ogg"
    yui "「マッ缶で！」"

    show head iroha school_uniform face_center happy
    voice "audio/voice/02/YUK/06/IR/ir012.ogg"
    iroha "「マッ缶ですよね？」"

    hide head
    voice "audio/voice/02/YUK/06/HA/ha019.ogg"
    hachiman "「なんで先に答えちゃうの？ 正解だからいいけど」"

    play sound "audio/sfx/interactions/se01_77_clothes_rustle.ogg"
    scene bg sky day
    with dissolve
    show head hiratsuka coat face_center vhappy
    voice "audio/voice/02/YUK/06/SIZ/siz010.ogg"
    hiratsuka "「では、イベントの成功を祝して——乾杯！」"

    hide head
    voice "audio/voice/02/YUK/06/MX/mx000.ogg"
    "みんな" "「乾杯」\n「乾杯！」\n「乾杯……」"

    hachiman "（まだイベント終わってないけどな……）"

    voice "audio/voice/02/YUK/06/HA/ha020.ogg"
    hachiman "「……乾杯」"

    stop music fadeout 1.0
    scene black
    with Dissolve(0.5)
    pause 1.5
    return
