label ch02_yukino_06_stalls:
    play music "audio/bgm/bgm08_morning_comes_over_them_loop.ogg"
    play sound "audio/sfx/large-group/se05_300_crowd_murmur.ogg"
    play music "audio/bgm/bgm61_whoever_has_fun_wins_loop.ogg"
    play sound "audio/sfx/steps/se00_15_group_walking_toward_2_ringing.ogg"
    scene bg event_stage day
    show yukino school_uniform mid_right pout at kan_ch01_stand(960) zorder 3
    show iroha school_uniform mid_center happy at kan_ch01_stand(426) zorder 2
    show yui school_uniform mid_center happy at kan_ch01_stand(1494) zorder 1
    with dissolve
    voice "audio/voice/02/YUK/06/HA/ha021.ogg"
    hachiman "「……出店でも見て回るか」"

    show iroha school_uniform mid_center vhappy
    show yui school_uniform mid_center vhappy
    with dissolve
    show head iroha school_uniform face_center vhappy
    voice "audio/voice/02/YUK/06/IR/ir014.ogg"
    iroha "「良いじゃないですか！」"

    show head yui school_uniform face_center vhappy
    voice "audio/voice/02/YUK/06/YUI/yui028.ogg"
    yui "「賛成ー！ 今日はずっと動き回ってたし、あたしお腹空いちゃったー」"

    show head hiratsuka coat face_center happy
    voice "audio/voice/02/YUK/06/SIZ/siz011.ogg"
    hiratsuka "「存分に楽しんできたまえ」"

    show head yukino school_uniform face_right pout
    voice "audio/voice/02/YUK/06/YUK/yuk012.ogg"
    yukino "「はい、行ってきます」"

    play sound "audio/sfx/steps/se00_11_group_walking_away_2_ringing.ogg"
    scene bg sky day
    with dissolve
    hide head
    voice "audio/voice/02/YUK/06/HA/ha022.ogg"
    hachiman "「さて、じゃあどこに……」"

    stop sound
    show head meguri school_uniform face_center happy at kan_head_silhouette
    voice "audio/voice/02/YUK/06/ME/me000.ogg"
    unknown_female "「あ！ みんなー！」"

    stop music fadeout 0.4
    hide head
    hachiman "（この声は……）"

    play music "audio/bgm/bgm41_peaceful_days_are_precious_loop.ogg"
    scene bg event_stage day
    show meguri coat mid_center vhappy at kan_ch01_stand(960) zorder 3
    with dissolve
    show head meguri coat face_center vhappy
    voice "audio/voice/02/YUK/06/ME/me001.ogg"
    meguri "「みんな、お疲れさま〜」"

    show head yukino school_uniform face_right pout
    voice "audio/voice/02/YUK/06/YUK/yuk013.ogg"
    yukino "「城廻先輩」"

    show head yui school_uniform face_center happy
    voice "audio/voice/02/YUK/06/YUI/yui029.ogg"
    yui "「めぐり先輩！ 来てくれたんですね！」"

    show meguri coat mid_center happy
    with dissolve
    show head meguri coat face_center happy
    voice "audio/voice/02/YUK/06/ME/me002.ogg"
    meguri "「うん！ イベントの日程、平塚先生から聞いてたから。みんなの活躍をこの目に焼き付けなくちゃって思ってねー」"

    hide head
    hachiman "（めぐり先輩、なんていい人なんだ……俺も私服めぐりんを目に焼き付けておかなくちゃ！）"

    show meguri coat mid_center vhappy
    with dissolve
    show head meguri coat face_center vhappy
    voice "audio/voice/02/YUK/06/ME/me003.ogg"
    meguri "「あ、そういえばこれ！ 見たよー！ 恋人たちの千葉！」"

    voice "audio/voice/02/YUK/06/ME/me004.ogg"
    meguri "「こんなしっかりした冊子を作れるなんて、さすがだね！ 本当すごいよー！」"

    show head yukino school_uniform face_right pout
    voice "audio/voice/02/YUK/06/YUK/yuk014.ogg"
    yukino "「ありがとうございます」"

    show head meguri coat face_center vhappy
    voice "audio/voice/02/YUK/06/ME/me005.ogg"
    meguri "「写真もたくさんあって読みやすいし。これ、みんなで取材に行ったんだよね？ いいなー、青春って感じがするよー」"

    show head yukino school_uniform face_right frown
    voice "audio/voice/02/YUK/06/YUK/yuk015.ogg"
    yukino "「えぇ……まぁ……」"

    show meguri coat mid_center happy at kan_ch01_stand(552)
    show iroha school_uniform mid_center happy at kan_ch01_stand(1368) zorder 2
    with dissolve
    show head iroha school_uniform face_center happy
    voice "audio/voice/02/YUK/06/IR/ir015.ogg"
    iroha "「あ、ありがとうございますー！ そういえば城廻先輩！ ステージも見てくれました？」"

    show head meguri coat face_center happy
    voice "audio/voice/02/YUK/06/ME/me006.ogg"
    meguri "「もちろん！ ステージもとっても良かったよ！ あれも、生徒会と奉仕部が主導でやったんだよね？」"

    show head iroha school_uniform face_center happy
    voice "audio/voice/02/YUK/06/IR/ir016.ogg"
    iroha "「どちらかというと奉仕部がメインでした。ね、先輩？」"

    hide iroha
    show meguri coat mid_center happy at kan_ch01_stand(960)
    with dissolve
    hide head
    hachiman "（なんで俺に振るんだよ……）"

    voice "audio/voice/02/YUK/06/HA/ha023.ogg"
    hachiman "「まぁ……商工会議所から1ステージ分の枠を与えられたから、やっただけなんですけどね……。それに出演したのは合唱部と吹奏楽部ですし」"

    show head meguri coat face_center happy
    $ kan_face_at(4.6, "meguri vhappy")
    voice "audio/voice/02/YUK/06/ME/me007.ogg"
    show meguri speaking
    meguri "「でもでも、小冊子も作って、ステージの企画までやったんでしょう！ 本当にすごいよー！」"
    show meguri -speaking

    hide head
    voice "audio/voice/02/YUK/06/HA/ha024.ogg"
    hachiman "「ど、ども……」"

    hachiman "（あぁ……なんだろう、このポジティブなオーラ。めぐり先輩と話してると、負のオーラが消えていくのがわかる……。つまり俺という存在が消滅してしまう……）"

    show meguri coat mid_center happy
    with dissolve
    show head meguri coat face_center happy
    voice "audio/voice/02/YUK/06/ME/me008.ogg"
    meguri "「じゃあ私、そろそろ行くね。みんな、本当にお疲れさま！ 卒業してからも、生徒会と奉仕部の活動、応援するからね！」"

    show head iroha school_uniform face_right happy
    voice "audio/voice/02/YUK/06/IR/ir017.ogg"
    iroha "「はいー」"

    show head yui school_uniform face_center happy
    voice "audio/voice/02/YUK/06/YUI/yui030.ogg"
    yui "「めぐり先輩、またー！」"

    play sound "audio/sfx/steps/se00_03_walking_away_2.ogg"
    hide meguri
    with dissolve
    hide head
    hachiman "（ほんっと歩くヒーリングスポットだな、あの人……）"

    "『めぐりん効果』で癒やされたおかげか、少しだけ体が軽くなった気がした。"

    stop music fadeout 1.0
    scene black
    with Dissolve(0.5)
    pause 1.5
    return
