label ch01_yukino_03:
    window auto hide
    play music "audio/bgm/bgm61_whoever_has_fun_wins_loop.ogg"
    scene bg theme_park_station day
    with dissolve
    "取材当日。電車に揺られ、降り立ったのは舞浜駅。集合場所へ向かうと、すでに他の面々は揃っていた。"

    show yukino coat mid_right pout at kan_ch01_stand(960) zorder 3
    show yui coat mid_center happy at kan_ch01_stand(300) zorder 2
    show iroha coat mid_left annoyed at kan_ch01_stand(1494) zorder 1
    with dissolve
    show head yui coat face_center happy
    voice "audio/voice/01/YUK/03/YUI/yui000.ogg"
    yui "「ヒッキー、やっはろー！」"

    hide head
    hachiman "（よそでその挨拶すんのやめろ……）"

    show head iroha coat face_left annoyed
    voice "audio/voice/01/YUK/03/IR/ir000.ogg"
    iroha "「先輩おっそーい。立場的には先輩が1番早く来てなきゃいけなくないですかー？」"

    hide head
    voice "audio/voice/01/YUK/03/HA/ha000.ogg"
    hachiman "「なにそれ……暗に、俺が1番下っ端って言ってる……？」"

    show head yukino coat face_right pout
    voice "audio/voice/01/YUK/03/YUK/yuk000.ogg"
    yukino "「早合点は良くないわ。海外では、重役ほど早く出勤してくる傾向にあるそうよ」"

    hide head
    voice "audio/voice/01/YUK/03/HA/ha001.ogg"
    hachiman "「さすがユキペディアさん。よく知っているな。つまり、一色は、俺を重役クラスだと認識していると」"

    show head yukino coat face_right pout
    voice "audio/voice/01/YUK/03/YUK/yuk001.ogg"
    yukino "「いいえ比企谷くん、ここは日本よ。下っ端が1番最後にご到着だなんて、どういう了見かしら。ねぇ、一色さん？」"

    show iroha coat mid_left happy
    with dissolve
    show head iroha coat face_left happy
    voice "audio/voice/01/YUK/03/IR/ir001.ogg"
    iroha "「ですです、そうです」"

    hide head
    voice "audio/voice/01/YUK/03/HA/ha002.ogg"
    hachiman "「SoDeathか……」"

    show yukino coat mid_center vhappy
    with dissolve
    show head yukino coat face_center vhappy
    voice "audio/voice/01/YUK/03/YUK/yuk002.ogg"
    yukino "「ふふ。まぁ、待ち合わせ時刻には間に合っているわけだし、大目に見てあげましょう」"

    hide head
    voice "audio/voice/01/YUK/03/HA/ha003.ogg"
    hachiman "「あら、それはどうも。ありがとね？」"

    hachiman "（雪ノ下、上機嫌っぽいな。よっぽどディスティニーランドが楽しみだったんだね！）"

    show yukino coat mid_right pout
    with dissolve
    show head yukino coat face_right pout
    voice "audio/voice/01/YUK/03/YUK/yuk003.ogg"
    yukino "「それじゃあ、みんな揃ったことだし行きましょうか」"

    hide head
    voice "audio/voice/01/YUK/03/HA/ha004.ogg"
    hachiman "「あぁ……うん……。や、ちょっと待って？」"

    window auto hide
    stop music fadeout 0.5
    pause 0.5
    hide yukino
    hide yui
    hide iroha
    with Dissolve(0.25)
    pause 1.5
    play music "audio/bgm/bgm40_tobe_in_top_form_loop.ogg"
    hide yukino
    hide yui
    hide iroha
    show hayama winter_coat far_right happy at kan_ch01_stand(759) zorder 3
    show yumiko coat far_left vhappy at kan_ch01_stand(1161) zorder 2
    show tobe coat far_center vhappy at kan_ch01_stand(1620) zorder 1
    show ebina coat far_left vhappy at kan_ch01_stand(300) zorder 0
    with dissolve
    show head tobe coat face_center vhappy
    voice "audio/voice/01/YUK/03/TO/to000.ogg"
    tobe "「チョリーッス！」"

    show head ebina coat face_left vhappy
    voice "audio/voice/01/YUK/03/EB/eb000.ogg"
    ebina "「はろはろー」"

    show head hayama winter_coat face_right happy
    voice "audio/voice/01/YUK/03/HY/hy000.ogg"
    hayama "「……やぁ」"

    show head yumiko coat face_left vhappy
    voice "audio/voice/01/YUK/03/MIU/mxu000.ogg"
    yumiko "「ねー隼人ー、早く行こー？ あ、つかヒキオじゃん。なんでいんの？」"

    hide head
    hachiman "（あ、つかあーしさんじゃん。なんでいんの？ え、待って……なんで葉山たちがいるの？）"

    hide hayama
    hide yumiko
    hide tobe
    hide ebina
    show yui coat mid_center pout at kan_ch01_stand(960) zorder 3
    with dissolve
    voice "audio/voice/01/YUK/03/HA/ha005.ogg"
    hachiman "「おい、由比ヶ浜」"

    show head yui coat face_center pout
    voice "audio/voice/01/YUK/03/YUI/yui001.ogg"
    yui "「あ、う、これはえーっと……。ランド行くって話したら、優美子たちも行けるーってなって……」"

    hide head
    voice "audio/voice/01/YUK/03/HA/ha006.ogg"
    hachiman "「ほう」"

    hide yui
    show hayama winter_coat mid_center relieved at kan_ch01_stand(960) zorder 3
    with dissolve
    show head hayama winter_coat face_center relieved
    $ kan_face_at(6.9, "hayama mid_right sad")
    voice "audio/voice/01/YUK/03/HY/hy001.ogg"
    show hayama speaking
    hayama "「悪い、比企谷。君の邪魔する気はないんだが、話が盛り上がっちゃってな……。まぁ、ご覧の通りだ」"
    show hayama -speaking

    hide hayama
    show tobe coat far_center vhappy at kan_ch01_stand(1368) zorder 2
    show ebina coat far_center happy at kan_ch01_stand(552) zorder 1
    with dissolve
    show head tobe coat face_center vhappy
    voice "audio/voice/01/YUK/03/TO/to001.ogg"
    tobe "「っべー！ バレンタインのランドとかマジ上がるでしょー！ なんつーの？ 俺、そういうイベントごと敏感っつーか？ 記念日的なの、大事にするタイプだし？」"

    hide head
    "葉山が呆れたように見た先では、戸部がちらちら海老名さんを気にした風に「こんなDQNな俺でも」アピールを健気に続けていた。"

    "一方、海老名さんはと言えば——"

    show ebina coat far_left worried
    with dissolve
    show head ebina coat face_left worried
    voice "audio/voice/01/YUK/03/EB/eb001.ogg"
    ebina "「うんうん！ こんなイベントに男子が揃ったらいろんな部分が敏感になっちゃうよね！ そして、今日がふたりの記念日になるの！ 腐雄雄雄雄雄雄っ！ そんな記念日、大事にしたーい！」"

    show head tobe coat face_center vhappy
    voice "audio/voice/01/YUK/03/TO/to002.ogg"
    tobe "「FOOOOOO！ だべー！ ほんとそれだわ〜！」"

    hide head
    voice "audio/voice/01/YUK/03/HA/ha007.ogg"
    hachiman "「……なるほど。こういうノリならまぁ来るわな……」"

    show yumiko coat far_left unimpressed at kan_ch01_stand(960) zorder 3
    with dissolve
    show head yumiko coat face_left unimpressed
    $ kan_face_at(3.3, "yumiko far_center angry")
    voice "audio/voice/01/YUK/03/MIU/mxu001.ogg"
    show yumiko speaking
    yumiko "「海老名、鼻血。つか擬態しろし。あと、戸部。るっさい」"
    show yumiko -speaking

    show tobe coat far_center worried
    with dissolve
    show head tobe coat face_center worried
    voice "audio/voice/01/YUK/03/TO/to003.ogg"
    tobe "「っべー……」"

    show yumiko coat far_center happy
    with dissolve
    show head yumiko coat face_center happy
    voice "audio/voice/01/YUK/03/MIU/mxu002.ogg"
    yumiko "「つかヒキオ。別にあーしらのこと気にしなくていいから。結衣は仕事なんでしょ？ じゃ基本別行動で、タイミング合えば合流すればいいってだけだし。ね、隼人」"

    hide yumiko
    hide tobe
    hide ebina
    show hayama winter_coat mid_center happy at kan_ch01_stand(960) zorder 3
    with dissolve
    show head hayama winter_coat face_center happy
    voice "audio/voice/01/YUK/03/HY/hy002.ogg"
    hayama "「そうだな」"

    show head yui coat face_right vhappy
    voice "audio/voice/01/YUK/03/YUI/yui002.ogg"
    yui "「うんうん！ そういう感じ！」"

    hide head
    voice "audio/voice/01/YUK/03/HA/ha008.ogg"
    hachiman "「ああ、まぁ、そういうんなら全然——」"

    show hayama winter_coat mid_center happy at kan_ch01_stand(552)
    show iroha coat mid_center happy at kan_ch01_stand(1368) zorder 2
    with dissolve
    show head iroha coat face_center happy
    voice "audio/voice/01/YUK/03/IR/ir002.ogg"
    iroha "「え〜！ そんな〜！ せっかくなんだしみんなで回ればいいじゃないですか〜！」"

    hide head
    voice "audio/voice/01/YUK/03/HA/ha009.ogg"
    hachiman "「え？ ちょ、一色……？」"

    show iroha coat mid_center vhappy
    with dissolve
    show head iroha coat face_center vhappy
    voice "audio/voice/01/YUK/03/IR/ir003.ogg"
    iroha "「葉山先輩たちにも取材手伝ってもらいましょうよ〜、先輩〜」"

    hide head
    hachiman "（え、怖っ、いろはす目が笑ってない、こっっっわっ！）"

    show iroha coat mid_right frown
    with dissolve
    hachiman "（ああ、そういうことね！？ 葉山と一緒に行動したいってわけね！？）"

    hachiman "（一色、まさにこの場所でフラれてんのになぁ……。それでも葉山に凸してくなんてガッツすごいな……）"

    hachiman "（いやでもそれとこれとは話が別だしな……。取材って、頭数増えれば捗るってもんでもないし……むしろ団体行動はフットワークも重くなるし……）"

    hide hayama
    show iroha coat near_center vhappy at kan_ch01_stand(960) zorder 3
    with dissolve
    show head iroha coat face_center vhappy
    voice "audio/voice/01/YUK/03/IR/ir004.ogg"
    iroha "「セ〜ンパイ？」"

    hide head
    hachiman "（いやだから怖ぇよ！ 近っ！ いい匂っ！ 怖っ！）"

    show head yumiko coat face_left unimpressed
    voice "audio/voice/01/YUK/03/MIU/mxu003.ogg"
    yumiko "「…………」"

    hide iroha
    show yumiko coat far_center happy at kan_ch01_stand(960) zorder 3
    with dissolve
    show head yumiko coat face_center happy
    voice "audio/voice/01/YUK/03/MIU/mxu004.ogg"
    yumiko "「つか仕事ってランド内の写真集めとか、そんなんでしょ？ だったら別行動のほうが効率よくない？」"

    show head yui coat face_center surprised
    voice "audio/voice/01/YUK/03/YUI/yui003.ogg"
    yui "「優美子……」"

    show hayama winter_coat far_center happy at kan_ch01_stand(552) zorder 3
    show yumiko coat far_center happy at kan_ch01_stand(1368) zorder 2
    with dissolve
    show head hayama winter_coat face_center happy
    voice "audio/voice/01/YUK/03/HY/hy003.ogg"
    hayama "「だな。俺たちも微力ながら取材の協力はさせてもらうよ。ただ、だからこそふた手に分かれたほうがいいんじゃないか？」"

    show head iroha coat face_center worried
    voice "audio/voice/01/YUK/03/IR/ir005.ogg"
    iroha "「えー、そうですかー？」"

    show yumiko coat far_center unimpressed
    with dissolve
    show head yumiko coat face_center unimpressed
    voice "audio/voice/01/YUK/03/MIU/mxu005.ogg"
    yumiko "「そうでしょ、普通に考えて」"

    show head iroha coat face_right unimpressed
    voice "audio/voice/01/YUK/03/IR/ir006.ogg"
    iroha "「はぁ、そうですか。まぁ、三浦先輩には聞いてないんですけど」"

    hide hayama
    show iroha coat far_right unimpressed at kan_ch01_stand(1368) zorder 3
    show yumiko coat far_left angry at kan_ch01_stand(552)
    with dissolve
    show head yumiko coat face_left angry
    voice "audio/voice/01/YUK/03/MIU/mxu006.ogg"
    yumiko "「は？」"

    show iroha coat far_right vhappy
    with dissolve
    show head iroha coat face_right vhappy
    voice "audio/voice/01/YUK/03/IR/ir007.ogg"
    iroha "「はい？」"

    show head tobe coat face_center sad
    voice "audio/voice/01/YUK/03/TO/to004.ogg"
    tobe "「っべー……。バチバチでしょこれ……。どうする……どうする俺……」"

    show tobe coat far_center vhappy at kan_ch01_stand(960) zorder 1
    with dissolve
    show head tobe coat face_center vhappy
    voice "audio/voice/01/YUK/03/TO/to005.ogg"
    tobe "「ま、まぁまぁ、アレだべ。なんつーの？ いい感じのタイミングでちょいちょい合流する的な？ そういう感じでどうよ？」"

    show iroha coat far_center vhappy
    show yumiko coat far_center frown
    with dissolve
    show head yumiko coat face_center frown
    voice "audio/voice/01/YUK/03/MIU/mxu007.ogg"
    yumiko "「戸部、うるさい」"

    show head iroha coat face_center vhappy
    voice "audio/voice/01/YUK/03/IR/ir008.ogg"
    iroha "「戸部先輩、うるさいですよ♪」"

    show tobe coat far_center sad
    with dissolve
    show head tobe coat face_center sad
    voice "audio/voice/01/YUK/03/TO/to006.ogg"
    tobe "「っべー……。隼人くぅ〜ん！」"

    hide iroha
    hide yumiko
    show hayama winter_coat far_center happy at kan_ch01_stand(552) zorder 3
    show tobe coat far_center sad at kan_ch01_stand(1368) zorder 2
    with dissolve
    show head hayama winter_coat face_center happy
    voice "audio/voice/01/YUK/03/HY/hy004.ogg"
    hayama "「今のは戸部が悪いな。とはいえ、手伝うなら、取材の方向性や記事の概要なんかを把握している人間が、こっちのグループにもひとりいてほしくはある……」"

    show tobe coat far_center frown
    with dissolve
    show head tobe coat face_center frown
    voice "audio/voice/01/YUK/03/TO/to007.ogg"
    tobe "「だ、だべ！ 誰かいたほうが取材も捗るべ！」"

    hide hayama
    hide tobe
    show ebina coat far_left happy at kan_ch01_stand(960) zorder 3
    with dissolve
    show head ebina coat face_left happy
    voice "audio/voice/01/YUK/03/EB/eb002.ogg"
    ebina "「だね。ヒキタニくんとかいると、いろいろ捗りそう……」"

    hide ebina
    show hayama winter_coat far_center happy at kan_ch01_stand(552) zorder 3
    show iroha coat far_center happy at kan_ch01_stand(1368) zorder 2
    with dissolve
    show head hayama winter_coat face_center happy
    voice "audio/voice/01/YUK/03/HY/hy005.ogg"
    hayama "「いろは、もしよかったら、俺たちと一緒に回って、いろいろ教えてくれないか」"

    show iroha coat far_center surprised
    with dissolve
    show head iroha coat face_center surprised
    $ kan_face_at(2.2, "iroha vhappy")
    voice "audio/voice/01/YUK/03/IR/ir009.ogg"
    show iroha speaking
    iroha "「え……いいんですか！？ 行きます行きます！ 行きたいですー！」"
    show iroha -speaking

    hide hayama
    hide iroha
    show yui coat mid_center pout at kan_ch01_stand(960) zorder 3
    with dissolve
    show head yui coat face_center pout
    voice "audio/voice/01/YUK/03/YUI/yui004.ogg"
    yui "「あ、や、でも、優美子が……」"

    hide yui
    show hayama winter_coat far_center happy at kan_ch01_stand(426) zorder 3
    show yumiko coat far_center happy at kan_ch01_stand(960) zorder 2
    show iroha coat far_center happy at kan_ch01_stand(1494) zorder 1
    with dissolve
    show head yumiko coat face_center happy
    voice "audio/voice/01/YUK/03/MIU/mxu008.ogg"
    yumiko "「ん。あーしも問題なし。結衣ー。これ、こっちで引き取るから。あーしらのこと、気にしないでいいかんね」"

    show iroha coat far_left annoyed
    with dissolve
    show head yui coat face_center happy
    voice "audio/voice/01/YUK/03/YUI/yui005.ogg"
    yui "「…………。そっか。うん、優美子、ありがと」"

    show head iroha coat face_left annoyed
    $ kan_face_at(1.8, "iroha far_center vhappy")
    voice "audio/voice/01/YUK/03/IR/ir010.ogg"
    show iroha speaking
    iroha "「《これ》ってなんですか……。まぁでもやったー！ ぜひぜひ葉山先輩たちとご一緒させてくださーい！」"
    show iroha -speaking

    show head hayama winter_coat face_center happy
    voice "audio/voice/01/YUK/03/HY/hy006.ogg"
    hayama "「というわけで、いいか？ 勝手に話を進めたみたいで悪いが……」"

    hide head
    voice "audio/voice/01/YUK/03/HA/ha010.ogg"
    hachiman "「あぁ、正直助かる」"

    hide hayama
    hide yumiko
    hide iroha
    show yukino coat mid_center pout at kan_ch01_stand(552) zorder 3
    show yui coat mid_center happy at kan_ch01_stand(1368) zorder 2
    with dissolve
    show head yukino coat face_center pout
    voice "audio/voice/01/YUK/03/YUK/yuk004.ogg"
    yukino "「そうね。お言葉に甘えさせてもらうわ」"

    show head yui coat face_center happy
    voice "audio/voice/01/YUK/03/YUI/yui006.ogg"
    yui "「うん……ありがとね、隼人くん、優美子」"

    hide yukino
    hide yui
    show tobe coat far_center vhappy at kan_ch01_stand(960) zorder 3
    with dissolve
    show head tobe coat face_center vhappy
    voice "audio/voice/01/YUK/03/TO/to008.ogg"
    tobe "「っしゃー！ そうと決まれば、急いでいくでしょー！ 早く早く！ 走る？ 駆ける？ って、翔は俺だったわー！」"

    show head yumiko coat face_left unimpressed
    voice "audio/voice/01/YUK/03/MIU/mxu009.ogg"
    yumiko "「は？ 知らないし」"

    show head iroha coat face_left sad
    voice "audio/voice/01/YUK/03/IR/ir011.ogg"
    iroha "「へー。そんな名前だったんですね」"

    show tobe coat far_center sad
    with dissolve
    show head tobe coat face_center sad
    voice "audio/voice/01/YUK/03/TO/to009.ogg"
    tobe "「ひどくね！？」"

    show tobe coat far_center happy at kan_ch01_stand(1368)
    show ebina coat far_center happy at kan_ch01_stand(552) zorder 2
    with dissolve
    show head ebina coat face_center happy
    voice "audio/voice/01/YUK/03/EB/eb003.ogg"
    ebina "「うーん。まぁ、ハヤ×カケも、悪くないかぁ……」"

    show head tobe coat face_center happy
    voice "audio/voice/01/YUK/03/TO/to010.ogg"
    tobe "「べ？」"

    hide tobe
    hide ebina
    show hayama winter_coat far_center happy at kan_ch01_stand(426) zorder 3
    show yumiko coat far_center happy at kan_ch01_stand(960) zorder 2
    show iroha coat far_center happy at kan_ch01_stand(1494) zorder 1
    with dissolve
    show head hayama winter_coat face_center happy
    voice "audio/voice/01/YUK/03/HY/hy007.ogg"
    hayama "「じゃあ、俺たちはお先に。また後で」"

    window auto hide
    play sound "audio/sfx/steps/se00_11_group_walking_away_2_ringing.ogg"
    hide hayama
    hide yumiko
    hide iroha
    with dissolve
    hide head
    pause 4.0
    voice "audio/voice/01/YUK/03/HA/ha011.ogg"
    hachiman "「……結果的にはお手柄だな、由比ヶ浜。でかした」"

    show yukino coat mid_right pout at kan_ch01_stand(552) zorder 3
    show yui coat mid_center surprised at kan_ch01_stand(1368) zorder 2
    with dissolve
    show head yui coat face_center surprised
    voice "audio/voice/01/YUK/03/YUI/yui007.ogg"
    yui "「へ？」"

    show head yukino coat face_right pout
    voice "audio/voice/01/YUK/03/YUK/yuk005.ogg"
    yukino "「ええ。あなたが三浦さんたちをそそのかしてくれたおかげで、労働力が倍になったわ」"

    show yui coat mid_center sad
    with dissolve
    show head yui coat face_center sad
    voice "audio/voice/01/YUK/03/YUI/yui008.ogg"
    yui "「言い方！ なんかあたし、すごいずる賢い子っぽい……」"

    show yukino coat mid_center annoyed
    with dissolve
    show head yukino coat face_center annoyed
    voice "audio/voice/01/YUK/03/YUK/yuk006.ogg"
    yukino "「あ、ごめんなさい。誤解を招く言い方だったわね。由比ヶ浜さんは、その、賢いわけではないものね……」"

    show yui coat mid_left frown
    with dissolve
    show head yui coat face_left frown
    voice "audio/voice/01/YUK/03/YUI/yui009.ogg"
    yui "「《ずるい》のほう否定して！」"

    show yukino coat mid_right pout
    with dissolve
    show head yukino coat face_right pout
    voice "audio/voice/01/YUK/03/YUK/yuk007.ogg"
    yukino "「冗談よ。……それじゃあ、私たちも行きましょうか」"

    show yui coat mid_left vhappy
    with dissolve
    show head yui coat face_left vhappy
    voice "audio/voice/01/YUK/03/YUI/yui010.ogg"
    yui "「……うん！ いっぱい取材して、いっぱい思い出作ろうね！」"

    hide head
    stop music fadeout 1.0
    scene black
    with Dissolve(0.5)
    pause 2.0
    return
