label ch02_yukino_10:
    window auto hide
    play music "audio/bgm/bgm43_understanding_by_crossing_paths_loop.ogg"
    scene bg event_stage day
    with dissolve
    "テントを離れたあと、俺はひとり会場の隅のベンチに腰掛けていた。"

    hachiman "（居場所がねぇ……）"

    hachiman "（おかしいなぁ。俺、このイベントの関係者のはずなのに、部外者感がハンパないんだよなぁ）"

    hachiman "（なんか食いに行くか？ いや、適当に本でも買って時間潰すか？ 幸い、イベントにかこつけて、親から金もらってきて懐に余裕はあるし……）"

    hachiman "（……いや、何しててもどうせ落ち着かねぇか。変な焦燥感は消える気がしない）"

    voice "audio/voice/02/YUK/10/HA/ha000.ogg"
    hachiman "「……はぁ」"

    show head hiratsuka coat face_center happy at kan_head_silhouette
    voice "audio/voice/02/YUK/10/SIZ/siz000.ogg"
    unknown_female "「ん？ 比企谷じゃないか」"

    show hiratsuka coat mid_center happy at kan_ch01_stand(960) zorder 3
    with dissolve
    hide head
    voice "audio/voice/02/YUK/10/HA/ha001.ogg"
    hachiman "「先生」"

    show head hiratsuka coat face_center happy
    voice "audio/voice/02/YUK/10/SIZ/siz001.ogg"
    hiratsuka "「なんだ、ひとりか？ 雪ノ下と由比ヶ浜は一緒じゃなかったのか？」"

    hide head
    voice "audio/voice/02/YUK/10/HA/ha002.ogg"
    hachiman "「あいつらならチョコ作りのワークショップ中ですよ」"

    show head hiratsuka coat face_center happy
    voice "audio/voice/02/YUK/10/SIZ/siz002.ogg"
    hiratsuka "「比企谷は参加しなかったのか？」"

    hide head
    voice "audio/voice/02/YUK/10/HA/ha003.ogg"
    hachiman "「……まぁ、そう、ほら、そういうのって衛生面が心配じゃないですか。だから抜け出してきました」"

    show hiratsuka coat mid_center unimpressed
    with dissolve
    show head hiratsuka coat face_center unimpressed
    voice "audio/voice/02/YUK/10/SIZ/siz003.ogg"
    hiratsuka "「気にしすぎじゃないか？ このフェスの衛生管理は、保健所も立ち会ってしっかりやってるみたいだぞ」"

    hide head
    voice "audio/voice/02/YUK/10/HA/ha004.ogg"
    hachiman "「ええ。だから俺が変な菌とか持ち込んじゃったら悪いなって」"

    show hiratsuka coat mid_center pout
    with dissolve
    show head hiratsuka coat face_center pout
    voice "audio/voice/02/YUK/10/SIZ/siz004.ogg"
    hiratsuka "「君は自分で自分を何だと思っているんだ……」"

    hide head
    voice "audio/voice/02/YUK/10/HA/ha005.ogg"
    hachiman "「比企谷菌と呼ばれていた過去が実際あるんで」"

    show hiratsuka coat mid_center sad
    with dissolve
    show head hiratsuka coat face_center sad
    $ kan_face_at(1.8, "hiratsuka pout")
    voice "audio/voice/02/YUK/10/SIZ/siz005.ogg"
    show hiratsuka speaking
    hiratsuka "「そ、そうか……今度ラーメン奢ってやるから、あまり過去は振り返るな。な？」"
    show hiratsuka -speaking

    show hiratsuka coat near_left happy
    with dissolve
    hide head
    "そう苦笑いを浮かべながら、平塚先生は俺の隣に腰掛けてきた。"

    play sound "audio/sfx/random/se10_328_bench_sit.ogg"
    show head hiratsuka coat face_left happy
    voice "audio/voice/02/YUK/10/SIZ/siz006.ogg"
    hiratsuka "「何かあったのか？」"

    hide head
    voice "audio/voice/02/YUK/10/HA/ha006.ogg"
    hachiman "「何もないからここにいるんですよねぇ……。なんならやることも任されてる仕事もないという……」"

    show hiratsuka coat near_left annoyed
    with dissolve
    show head hiratsuka coat face_left annoyed
    voice "audio/voice/02/YUK/10/SIZ/siz007.ogg"
    hiratsuka "「そうじゃない。わかってるくせにはぐらかすのは君の悪い癖だ」"

    hide head
    voice "audio/voice/02/YUK/10/HA/ha007.ogg"
    hachiman "「……」"

    show head hiratsuka coat face_left annoyed
    voice "audio/voice/02/YUK/10/SIZ/siz008.ogg"
    hiratsuka "「本当に何もないならそれでいい。話したくなければ話さなくていい」"

    show hiratsuka coat near_left pout
    with dissolve
    show head hiratsuka coat face_left pout
    voice "audio/voice/02/YUK/10/SIZ/siz009.ogg"
    hiratsuka "「ただここ最近、君たちの様子がおかしい気がしてな。これでも顧問としては心配はしてたんだ」"

    hide head
    voice "audio/voice/02/YUK/10/HA/ha008.ogg"
    hachiman "「俺たちは別にそんな……」"

    hachiman "（って、はぐらかす意味はない、な。こんだけ気にかけてくれてんのに……）"

    voice "audio/voice/02/YUK/10/HA/ha009.ogg"
    hachiman "「いや、正直わかんないんですよね。自分でも何がなんだか……」"

    show hiratsuka coat near_left annoyed
    with dissolve
    show head hiratsuka coat face_left annoyed
    voice "audio/voice/02/YUK/10/SIZ/siz010.ogg"
    hiratsuka "「ふむ……。聞こうか」"

    hide head
    "平塚先生の優しい声音に、俺はぽつりぽつりと話し始めていた。"

    "あの日、俺と雪ノ下の間で交わされた言葉を。"

    "それは説明や相談などとは程遠く、告解や懺悔に近かったのだと思う。"

    "気づけば、洗いざらい吐き出していた。"

    show hiratsuka coat near_left pout
    with dissolve
    show head hiratsuka coat face_left pout
    voice "audio/voice/02/YUK/10/SIZ/siz011.ogg"
    hiratsuka "「なるほど。それでああなっていたわけか」"

    hide head
    voice "audio/voice/02/YUK/10/HA/ha010.ogg"
    hachiman "「まぁそんな感じ……です」"

    voice "audio/voice/02/YUK/10/HA/ha011.ogg"
    hachiman "「結局、雪ノ下の言う通り……俺たちの関係は共依存でしかなかったんですかね……」"

    "あの時の、雪ノ下の言葉が脳裏によぎって、胸がチクリと痛む。"

    "依存し合う関係なんて、居心地は良いが、現状維持に甘えたもので、そこには進歩も、成長も、発展もない。"

    "だから雪ノ下は、それを断ち切ろうとしたのだ。"

    "そのことは、正しいことだと思う。"

    "なのに、何か釈然としないものが、俺の胸の中でくすぶり続けている。"

    show head hiratsuka coat face_left pout
    voice "audio/voice/02/YUK/10/SIZ/siz012.ogg"
    hiratsuka "「共依存か……穿った見方をすればそう受け取ることもできなくはない、くらいの話じゃないか？」"

    show hiratsuka coat near_left annoyed
    with dissolve
    show head hiratsuka coat face_left annoyed
    voice "audio/voice/02/YUK/10/SIZ/siz013.ogg"
    hiratsuka "「だが、私はそうは思わない。君も雪ノ下も、由比ヶ浜もそんな関係ではないよ」"

    voice "audio/voice/02/YUK/10/SIZ/siz014.ogg"
    hiratsuka "「ひと言で言い表せるなら、誰も人間関係で苦労しない。複雑だから、ひと言ふた言ではまとめきれないから、みんな悩んでるんだよ」"

    voice "audio/voice/02/YUK/10/SIZ/siz015.ogg"
    hiratsuka "「君たちの関係もそうさ。共依存なんて軽い言葉に収まるほど、底が浅い関係ではないだろ。だから比企谷、そんなわかりやすい記号で済ませるなよ」"

    hide head
    voice "audio/voice/02/YUK/10/HA/ha012.ogg"
    hachiman "「……！」"

    show head hiratsuka coat face_left annoyed
    voice "audio/voice/02/YUK/10/SIZ/siz016.ogg"
    hiratsuka "「それとも君の気持ちは、言葉ひとつで済むようなものなのか？」"

    hide head
    voice "audio/voice/02/YUK/10/HA/ha013.ogg"
    hachiman "「……まさか。たったひと言で、済まされちゃたまんないですよ。だいたい言葉なんかじゃ、うまく伝わらない」"

    show hiratsuka coat near_left happy
    with dissolve
    show head hiratsuka coat face_left happy
    voice "audio/voice/02/YUK/10/SIZ/siz017.ogg"
    hiratsuka "「そうだろう。自分の中で答えはあるのに、それを出す術を君は知らないだけさ。だからわかりやすい言葉で納得しようとする」"

    hide head
    voice "audio/voice/02/YUK/10/HA/ha014.ogg"
    hachiman "「…………」"

    show head hiratsuka coat face_left happy
    voice "audio/voice/02/YUK/10/SIZ/siz018.ogg"
    hiratsuka "「君は依存という言葉を、1度は飲み込もうとしたんだろう。彼女のことを気にしてな」"

    voice "audio/voice/02/YUK/10/SIZ/siz019.ogg"
    hiratsuka "「でも、そんな言葉じゃ納得できなくて、どう動けばいいかわからずに、こうしているんだ」"

    hide head
    voice "audio/voice/02/YUK/10/HA/ha015.ogg"
    hachiman "「……そうっすね」"

    hachiman "（今だって思考も思想も感情も、何も表しきれていない）"

    show hiratsuka coat near_left annoyed
    with dissolve
    show head hiratsuka coat face_left annoyed
    voice "audio/voice/02/YUK/10/SIZ/siz020.ogg"
    hiratsuka "「だからと言って、諦めてはいけない。君は……君たちの関係がその程度だと、認めてはいけない。言葉を尽くすんだ。比企谷」"

    voice "audio/voice/02/YUK/10/SIZ/siz021.ogg"
    hiratsuka "「格好悪くてもいいから、往生際悪く足掻いてみせろ」"

    voice "audio/voice/02/YUK/10/SIZ/siz022.ogg"
    hiratsuka "「いくらでも言葉を尽くして、言葉さえ信頼ならないなら、行動も合わせればいい。君なりの答えを出して、ぶつけるんだ」"

    hide head
    voice "audio/voice/02/YUK/10/HA/ha016.ogg"
    hachiman "「俺なりの……ですか？」"

    show head hiratsuka coat face_left annoyed
    voice "audio/voice/02/YUK/10/SIZ/siz023.ogg"
    hiratsuka "「そうだ。君なりの答えを出して、君ができることを考えて、全部やってみるといい」"

    hide head
    voice "audio/voice/02/YUK/10/HA/ha017.ogg"
    hachiman "「全部……そりゃ大変だ」"

    show head hiratsuka coat face_left annoyed
    voice "audio/voice/02/YUK/10/SIZ/siz024.ogg"
    hiratsuka "「だが、できないことじゃない。いや、君ならできると、私は信じているよ」"

    hide head
    voice "audio/voice/02/YUK/10/HA/ha018.ogg"
    hachiman "「……信頼、厚いっすね」"

    show hiratsuka coat near_left happy
    with dissolve
    show head hiratsuka coat face_left happy
    voice "audio/voice/02/YUK/10/SIZ/siz025.ogg"
    hiratsuka "「そりゃあな。私は君のことをいろいろと面倒くさいやつだとは思っているが、それもどれもひっくるめて、可愛い生徒だと思っている」"

    voice "audio/voice/02/YUK/10/SIZ/siz026.ogg"
    hiratsuka "「今まであった事態も、君なりに最善を尽くして解決していった。だから今回も大丈夫だと信じている」"

    hide head
    voice "audio/voice/02/YUK/10/HA/ha019.ogg"
    hachiman "「先生……」"

    show hiratsuka coat near_left unimpressed
    with dissolve
    show head hiratsuka coat face_left unimpressed
    voice "audio/voice/02/YUK/10/SIZ/siz027.ogg"
    hiratsuka "「まぁ、やり方は最悪だけどな」"

    hide head
    voice "audio/voice/02/YUK/10/HA/ha020.ogg"
    hachiman "「そのひと言はいらなかったなぁ……」"

    play sound "audio/sfx/random/se10_328_bench_sit.ogg"
    show hiratsuka coat mid_center happy
    with dissolve
    show head hiratsuka coat face_center happy
    voice "audio/voice/02/YUK/10/SIZ/siz028.ogg"
    hiratsuka "「さてと、そろそろ私は行くとしよう」"

    show hiratsuka coat mid_center vhappy
    with dissolve
    show head hiratsuka coat face_center vhappy
    voice "audio/voice/02/YUK/10/SIZ/siz029.ogg"
    hiratsuka "「頑張れよ。比企谷」"

    hide head
    voice "audio/voice/02/YUK/10/HA/ha021.ogg"
    hachiman "「……はい」"

    hide hiratsuka
    with dissolve
    hachiman "（自分なりの答えを出して、言葉を、行動を尽くして……やれることはすべてやれ……か）"

    hachiman "（俺の答え……）"

    hachiman "（それを、どう伝えればいい……？）"

    "考える。"

    "何度も、何度も繰り返し考え続ける。"

    stop music fadeout 0.4
    "すると……。"

    stop music fadeout 0.4
    play sound "audio/sfx/steps/se00_29_step_2.ogg"
    show head yui school_uniform face_center happy at kan_head_silhouette
    voice "audio/voice/02/YUK/10/YUI/yui000.ogg"
    unknown_female "「——ここにいたんだ」"

    show yui school_uniform mid_center angry at kan_ch01_stand(960) zorder 3
    with dissolve
    hide head
    voice "audio/voice/02/YUK/10/HA/ha022.ogg"
    hachiman "「……由比ヶ浜？ 雪ノ下とは一緒じゃないのか？」"

    show head yui school_uniform face_center angry
    voice "audio/voice/02/YUK/10/YUI/yui001.ogg"
    yui "「うん……。あたしが、ヒッキーにだけ、用があったから」"

    hide head
    voice "audio/voice/02/YUK/10/HA/ha023.ogg"
    hachiman "「俺に？」"

    show head yui school_uniform face_center angry
    voice "audio/voice/02/YUK/10/YUI/yui002.ogg"
    yui "「うん……あのね……」"

    show yui school_uniform mid_center happy
    with dissolve
    show head yui school_uniform face_center happy
    voice "audio/voice/02/YUK/10/YUI/yui003.ogg"
    yui "「チョコ渡しに来たよ。ヒッキー」"

    hide head
    return
