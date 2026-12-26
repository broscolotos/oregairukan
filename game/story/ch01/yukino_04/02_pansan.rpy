label ch01_yukino_04_pansan:
    scene bg theme_park_street day
    show yukino coat mid_center pout at kan_ch01_stand(552) zorder 3
    show yui coat mid_center happy at kan_ch01_stand(1368) zorder 2
    with dissolve
    voice "audio/voice/01/YUK/04/HA/ha017.ogg"
    hachiman "「パンさんのアトラクションだな」"

    show yukino coat mid_right vhappy
    with dissolve
    show head yukino coat face_right vhappy
    voice "audio/voice/01/YUK/04/YUK/yuk024.ogg"
    yukino "「……そう。そうね。そうよね。それしかないわね。では行きましょうか」"

    show yui coat mid_left vhappy
    with dissolve
    show head yui coat face_left vhappy
    voice "audio/voice/01/YUK/04/YUI/yui018.ogg"
    yui "「良かったね。ゆきのん！」"

    show yukino coat mid_center blush
    with dissolve
    show head yukino coat face_center blush
    voice "audio/voice/01/YUK/04/YUK/yuk025.ogg"
    yukino "「な、何が良かったのか、わからないのだけれど……」"

    hide head
    hachiman "（いやいや、めちゃくちゃ嬉しそうに顔綻ばせておいて何を……もしかしてお気づきでない？）"

    show yukino coat mid_right pout
    with dissolve
    show head yukino coat face_right pout
    voice "audio/voice/01/YUK/04/YUK/yuk026.ogg"
    yukino "「……とにかく、急ぎましょう」"

    window auto hide
    stop music fadeout 0.4
    scene black
    with wipe_left_soft
    pause 2.0
    play sound "audio/sfx/vehicle/se06_313_target_hit.ogg"
    play music "audio/bgm/bgm45_sometimes_running_wild_helps_loop.ogg"
    scene ev panda_shooting a
    with wipe_left_soft
    hide head
    voice "audio/voice/01/YUK/04/YUK/yuk027.ogg"
    yukino "「由比ヶ浜さん、笹の葉の後ろに的があるわ」"

    voice "audio/voice/01/YUK/04/YUI/yui019.ogg"
    yui "「え？ あっ、ホントだ！ えーっと、狙って……うりゃっ！」"

    play sound "audio/sfx/vehicle/se06_312_target_beep.ogg"
    voice "audio/voice/01/YUK/04/YUI/yui020.ogg"
    yui "「あ……当たった！ 当たったよ、ゆきのん！」"

    voice "audio/voice/01/YUK/04/YUK/yuk028.ogg"
    yukino "「喜ぶのはあとよ。次は竹林の奥」"

    voice "audio/voice/01/YUK/04/YUI/yui021.ogg"
    yui "「えっ……！？ わわっ！」"

    play ambient "audio/sfx/vehicle/se06_314_shot_hit_ding.ogg" noloop
    voice "audio/voice/01/YUK/04/YUK/yuk029.ogg"
    yukino "「比企谷くん、ぼーっとしないで。すぐに星型の的が出るわ」"

    voice "audio/voice/01/YUK/04/HA/ha018.ogg"
    hachiman "「あ、あぁ……」"

    play sound "audio/sfx/vehicle/se06_313_target_hit.ogg"
    hachiman "（マジで星型だった……。こいつ、どんだけやり込んでるんだよ……）"

    voice "audio/voice/01/YUK/04/YUI/yui022.ogg"
    yui "「ゆきのん、すごっ！ 的の場所、全部知ってるんだ？」"

    voice "audio/voice/01/YUK/04/YUK/yuk030.ogg"
    yukino "「このぐらい当然よ」"

    voice "audio/voice/01/YUK/04/YUK/yuk031.ogg"
    yukino "「それよりも油断しないで。次からさらに難易度が高くなるわよ」"

    voice "audio/voice/01/YUK/04/YUI/yui023.ogg"
    yui "「う、うん、わかった！」"

    voice "audio/voice/01/YUK/04/YUK/yuk032.ogg"
    yukino "「比企谷くん、そっちは的の数が増えるから、私も援護するわ。あなたが撃ち漏らしたものを抑えていくから、気にせずやって」"

    voice "audio/voice/01/YUK/04/HA/ha019.ogg"
    hachiman "「……了解」"

    hachiman "（こういうアトラクションの得点って、ゲーセンのやつと違ってそこまで躍起になって上げようとするもんじゃないと思うんだが……負けず嫌いというかなんというか……）"

    voice "audio/voice/01/YUK/04/YUK/yuk033.ogg"
    yukino "「——比企谷くん、後ろ」"

    voice "audio/voice/01/YUK/04/HA/ha020.ogg"
    hachiman "「は……？」"

    play sound "audio/sfx/vehicle/se06_312_target_beep.ogg"
    voice "audio/voice/01/YUK/04/YUK/yuk034.ogg"
    yukino "「ふぅ……今みたいに死角から急に現れてくる的もあるから、気を抜かないで」"

    voice "audio/voice/01/YUK/04/HA/ha021.ogg"
    hachiman "「お、おう……」"

    hachiman "（死角の的まで把握してるの？ しかも1発って……ガチ勢怖ぁ……）"

    "その後も、雪ノ下に指示を受けながら、俺たちはスコアを稼いでいくのだった。"

    stop music fadeout 0.5
    scene black
    with Dissolve(0.5)
    pause 1.2
    play music "audio/bgm/bgm08_morning_comes_over_them_loop.ogg"
    scene bg theme_park_street day
    with Dissolve(0.5)
    "記録としてスコア表の前で撮影してから、メイン広場に戻ってきた。"

    show yukino coat mid_right pout at kan_ch01_stand(552) zorder 3
    show yui coat mid_center happy at kan_ch01_stand(1368) zorder 2
    with dissolve
    show head yukino coat face_right pout
    voice "audio/voice/01/YUK/04/YUK/yuk035.ogg"
    yukino "「ふたりとも、お疲れさま」"

    show yui coat mid_left vhappy
    with dissolve
    show head yui coat face_left vhappy
    voice "audio/voice/01/YUK/04/YUI/yui024.ogg"
    yui "「ゆきのん、本当にすごいよ！ あたし、あんな得点初めて見た！」"

    show head yukino coat face_right pout
    voice "audio/voice/01/YUK/04/YUK/yuk036.ogg"
    yukino "「あの点数には私も驚いたわ。ふたりが協力してくれたおかげね」"

    hide head
    voice "audio/voice/01/YUK/04/HA/ha022.ogg"
    hachiman "「まぁデイリーのトップスコアなんて、プロプレイヤーじゃない限りまず見ないしな……。1番上に表示された時は運営側のミスじゃないか疑ったわ」"

    show head yui coat face_left vhappy
    voice "audio/voice/01/YUK/04/YUI/yui025.ogg"
    yui "「このトップスコアのことを記事にしたら絶対面白いと思う！ 次の挑戦者求む、みたいな？」"

    hide head
    voice "audio/voice/01/YUK/04/HA/ha023.ogg"
    hachiman "「いつの時代のゲーセン？ 最近なかなかいないだろ、俺より強い奴に会いに行く奴……」"

    show yukino coat mid_right frown
    with dissolve
    show head yukino coat face_right frown
    voice "audio/voice/01/YUK/04/YUK/yuk037.ogg"
    yukino "「カップル向けではないことは確かね……」"

    show yui coat mid_center sad
    with dissolve
    show head yui coat face_center sad
    voice "audio/voice/01/YUK/04/YUI/yui026.ogg"
    yui "「うぅ、そっか……残念」"

    show yukino coat mid_right pout
    with dissolve
    show head yukino coat face_right pout
    voice "audio/voice/01/YUK/04/YUK/yuk038.ogg"
    yukino "「……でも、良い思い出にはなったんじゃないかしら」"

    show yui coat mid_left vhappy
    with dissolve
    show head yui coat face_left vhappy
    voice "audio/voice/01/YUK/04/YUI/yui027.ogg"
    yui "「！ だよね！」"

    show yui coat mid_left happy
    with dissolve
    show head yui coat face_left happy
    voice "audio/voice/01/YUK/04/YUI/yui028.ogg"
    yui "「あ、そうだ！ さっきスコア表の前で一緒に撮った写真、SNSにあげていい！？ みんなにも自慢したい！」"

    show yukino coat mid_center blush
    with dissolve
    show head yukino coat face_center blush
    voice "audio/voice/01/YUK/04/YUK/yuk039.ogg"
    yukino "「それはさすがに恥ずかしいからやめて……」"

    hide head
    hachiman "（ホントだよ……）"

    return
