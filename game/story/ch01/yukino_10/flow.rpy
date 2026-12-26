label ch01_yukino_10:
    window auto hide
    play music "audio/bgm/bgm55_yukino_the_ice_queen_loop.ogg"
    scene bg theme_park_terrace evening
    with dissolve
    "ふたりの背中を見送ったあと、近くのベンチに腰掛け、一息つく。"

    voice "audio/voice/01/YUK/10/YUK/yuk000.ogg"
    yukino "「ふぅ……」"

    "体調は今ひとつ……。"

    "自分の体力は把握していたつもりだったけれど、知らず知らずのうちにはしゃぎすぎてしまっていたらしい。"

    "……それくらい、楽しい時間を過ごしていたのだろう。"

    "そっと胸元に触れると、鼓動は未だとくりとくりと脈打ち、ほのかな高揚感を巡らせて、頬や耳を赤く染める。"

    yukino "（……まさか気付くなんてね）"

    yukino "（私を休ませるために、わざわざ持って回った言い方で、適当なことばっかり並べて、由比ヶ浜さんまで巻き込んで……）"

    "でもそれが、彼の中での最善の手段だったのだ。"

    yukino "（本当、不器用な人……）"

    "ふと、口元が綻んでいたことに気づく。"

    "こんな些細なことで、頬が緩むだなんて、少し前なら想像もできなかった。"

    "けれど、こんな顔、誰かに見せられたものではないから。"

    window auto hide
    pause 0.2
    scene black
    with ImageDissolve(im.Scale("images/mask/eye.webp", 1920, 1080), 0.6, 64, reverse=True)
    pause 0.3
    "私は咳払いの振りして、そっと口元に両手をあてがい、……そのまま顔を覆い隠す。"

    yukino "（本当、不器用……）"

    window auto hide
    pause 0.3
    scene bg theme_park_terrace evening
    with ImageDissolve(im.Scale("images/mask/eye.webp", 1920, 1080), 0.6, 64)
    yukino "（そろそろ大丈夫そう……。少し休みすぎちゃった……）"

    yukino "（ふたりは今どの辺りかしら？ エレクトリックパレードが始まる前に、合流できればいいけれど……）"

    show iroha coat mid_center surprised at kan_ch01_stand(960) zorder 3
    with dissolve
    show head iroha coat face_center surprised
    voice "audio/voice/01/YUK/10/IR/ir000.ogg"
    iroha "「あれ、雪ノ下先輩？」"

    hide head
    voice "audio/voice/01/YUK/10/YUK/yuk001.ogg"
    yukino "「……一色さん」"

    hide iroha
    show tobe coat far_center vhappy at kan_ch01_stand(1368) zorder 3
    show ebina coat far_center vhappy at kan_ch01_stand(552) zorder 2
    with dissolve
    show head tobe coat face_center vhappy
    voice "audio/voice/01/YUK/10/TO/to000.ogg"
    tobe "「おっ！ 雪ノ下さんじゃん！ ウェーイ！」"

    show head ebina coat face_center vhappy
    voice "audio/voice/01/YUK/10/EB/eb000.ogg"
    ebina "「はろはろー。楽しんでるー？」"

    hide tobe
    hide ebina
    show iroha coat mid_center happy at kan_ch01_stand(960) zorder 3
    with dissolve
    show head iroha coat face_center happy
    voice "audio/voice/01/YUK/10/IR/ir001.ogg"
    iroha "「……先輩と結衣先輩は？ どうしたんです？」"

    hide iroha
    show hayama winter_coat far_center sad at kan_ch01_stand(720) zorder 3
    show yumiko coat far_center happy at kan_ch01_stand(1200) zorder 2
    with dissolve
    show head hayama winter_coat face_center sad
    voice "audio/voice/01/YUK/10/HY/hy000.ogg"
    hayama "「一緒じゃないのか？」"

    hide head
    voice "audio/voice/01/YUK/10/YUK/yuk002.ogg"
    yukino "「え、ええ。私がちょっと体調を崩してしまったから、少し休憩させてもらっていたの。取材はふたりに任せたわ」"

    show head hayama winter_coat face_center sad
    voice "audio/voice/01/YUK/10/HY/hy001.ogg"
    hayama "「……そうか」"

    show head yumiko coat face_center happy
    voice "audio/voice/01/YUK/10/MIU/mxu000.ogg"
    yumiko "「ふーん……そ。結衣とヒキオが……」"

    hide hayama
    hide yumiko
    show iroha coat mid_center frown at kan_ch01_stand(960) zorder 3
    with dissolve
    show head iroha coat face_center frown
    voice "audio/voice/01/YUK/10/IR/ir002.ogg"
    iroha "「体調はもう大丈夫なんですか？」"

    hide head
    voice "audio/voice/01/YUK/10/YUK/yuk003.ogg"
    yukino "「ええ。なので、これからふたりと合流しようと思っていたところ」"

    voice "audio/voice/01/YUK/10/YUK/yuk004.ogg"
    yukino "「一色さんのほうはどう？ 取材、順調に進んでる？」"

    show iroha coat mid_center happy
    with dissolve
    show head iroha coat face_center happy
    voice "audio/voice/01/YUK/10/IR/ir003.ogg"
    iroha "「バッチリです！」"

    hide head
    voice "audio/voice/01/YUK/10/YUK/yuk005.ogg"
    yukino "「そう。なら引き続き……」"

    show head yumiko coat face_left angry
    voice "audio/voice/01/YUK/10/MIU/mxu001.ogg"
    yumiko "「は？ バッチリ？ どこが？ 遊んでただけじゃない？ それも隼人にべったりくっついて……」"

    show iroha coat far_center annoyed at kan_ch01_stand(1368)
    show yumiko coat far_left angry at kan_ch01_stand(552) zorder 2
    with dissolve
    show head iroha coat face_center annoyed
    voice "audio/voice/01/YUK/10/IR/ir004.ogg"
    iroha "「はい？ それを言うなら三浦先輩のほうこそ……」"

    show yumiko coat far_center angry
    with dissolve
    show head yumiko coat face_center angry
    voice "audio/voice/01/YUK/10/MIU/mxu002.ogg"
    yumiko "「はぁ？ あーしはそんなことないんですけど」"

    show tobe coat far_center happy at kan_ch01_stand(960) zorder 1
    with dissolve
    show head tobe coat face_center happy
    voice "audio/voice/01/YUK/10/TO/to001.ogg"
    tobe "「ま、まぁまぁ、ふたりとも仲良くするべ。せっかくの夢の国じゃん？ ドリーミンに人類みな兄弟でラブアンドピースっしょ！ な？ なっ？」"

    show iroha coat far_center vhappy
    show yumiko coat far_center frown
    with dissolve
    show head yumiko coat face_center frown
    voice "audio/voice/01/YUK/10/MIU/mxu003.ogg"
    yumiko "「戸部うっさい」"

    show head iroha coat face_center vhappy
    voice "audio/voice/01/YUK/10/IR/ir005.ogg"
    iroha "「戸部先輩うるさいですよ♪」"

    show tobe coat far_center worried
    with dissolve
    show head tobe coat face_center worried
    voice "audio/voice/01/YUK/10/TO/to002.ogg"
    tobe "「っべー……」"

    hide head
    voice "audio/voice/01/YUK/10/YUK/yuk006.ogg"
    yukino "「……大変そうね」"

    hide iroha
    hide yumiko
    hide tobe
    show hayama winter_coat far_center happy at kan_ch01_stand(960) zorder 3
    with dissolve
    show head hayama winter_coat face_center happy
    voice "audio/voice/01/YUK/10/HY/hy002.ogg"
    hayama "「ははっ、賑やかでいいんじゃないか。これくらい遠慮なく言い合ってくれると、いっそ気持ちいいよ。裏であれこれやられるよりずっとマシさ」"

    hide head
    voice "audio/voice/01/YUK/10/YUK/yuk007.ogg"
    yukino "「そ、そう……。大変そうね……、その、生きるのが」"

    hide hayama
    show iroha coat mid_center happy at kan_ch01_stand(960) zorder 3
    with dissolve
    show head iroha coat face_center happy
    voice "audio/voice/01/YUK/10/IR/ir006.ogg"
    iroha "「あ、ていうか雪ノ下先輩、先輩たちとこれから合流するんですよね？ おふたりは今どこにいるんです？」"

    hide head
    voice "audio/voice/01/YUK/10/YUK/yuk008.ogg"
    yukino "「さぁ……。私もこれから連絡するところだったから」"

    show head ebina coat face_center angry
    voice "audio/voice/01/YUK/10/EB/eb001.ogg"
    ebina "「合流するにしても、パレードに向けてお客さんたちも動き出してるし、見つけるの大変かもねぇ」"

    hide head
    voice "audio/voice/01/YUK/10/YUK/yuk009.ogg"
    yukino "「ええ。何か、わかりやすい目印があればいいのだけれど……」"

    show iroha coat mid_center vhappy
    with dissolve
    show head iroha coat face_center vhappy
    voice "audio/voice/01/YUK/10/IR/ir007.ogg"
    iroha "「なら、先輩たちと合流できるまで、わたしたちと一緒に行きます？ ちょうどエレクトリックパレードの場所取りしようかなって思ってたので」"

    hide head
    voice "audio/voice/01/YUK/10/YUK/yuk010.ogg"
    yukino "「そうね……そうさせてもらおうかしら」"

    play sound "audio/sfx/steps/se00_11_group_walking_away_2_ringing.ogg"
    window auto hide
    scene black
    with wipe_left_soft
    pause 0.6
    play ambient "audio/sfx/large-group/se05_07l_park_crowd_loop.ogg" loop
    scene bg theme_park_street evening
    with wipe_left_soft
    voice "audio/voice/01/YUK/10/YUK/yuk011.ogg"
    yukino "「すごい人混みね……」"

    show iroha coat mid_left worried at kan_ch01_stand(960) zorder 3
    with dissolve
    show head iroha coat face_left worried
    voice "audio/voice/01/YUK/10/IR/ir008.ogg"
    iroha "「ですねぇ……先輩たちに連絡取れました？」"

    hide head
    voice "audio/voice/01/YUK/10/YUK/yuk012.ogg"
    yukino "「メッセージは送っているのだけれど……返信はまだね。まぁ、この人混みだと通知にも気付きづらいでしょうし、仕方ないわ」"

    show head iroha coat face_left worried
    voice "audio/voice/01/YUK/10/IR/ir009.ogg"
    iroha "「うーん、ちょっと待った方がいいですかね。このまま移動して行き違いになってもアレですし」"

    hide head
    voice "audio/voice/01/YUK/10/YUK/yuk013.ogg"
    yukino "「そうね……」"

    stop ambient
    hide iroha
    show hayama winter_coat far_center happy at kan_ch01_stand(759) zorder 3
    show yumiko coat far_center happy at kan_ch01_stand(1161) zorder 2
    show ebina coat far_center happy at kan_ch01_stand(300) zorder 1
    show tobe coat far_center happy at kan_ch01_stand(1620) zorder 0
    with dissolve
    voice "audio/voice/01/YUK/10/YUK/yuk014.ogg"
    yukino "「では、私はどこか落ち着けるところに移動するわ。誘ってもらった手前申し訳ないのだけれど……」"

    show head hayama winter_coat face_center happy
    voice "audio/voice/01/YUK/10/HY/hy003.ogg"
    hayama "「気にしないでくれ。確かにそのほうがふたりを見つけやすいだろうし」"

    show ebina coat far_left surprised
    with dissolve
    show head ebina coat face_left surprised
    voice "audio/voice/01/YUK/10/EB/eb002.ogg"
    ebina "「でもこの人混みだしねぇ。雪ノ下さん、ひとりで平気？」"

    hide head
    voice "audio/voice/01/YUK/10/YUK/yuk015.ogg"
    yukino "「私は別に……」"

    show head yumiko coat face_center happy
    voice "audio/voice/01/YUK/10/MIU/mxu004.ogg"
    yumiko "「あ。だったら、あーし一緒にいようか？」"

    hide hayama
    hide ebina
    hide tobe
    show iroha coat far_center surprised at kan_ch01_stand(1368) zorder 3
    show yumiko coat far_center happy at kan_ch01_stand(552)
    with dissolve
    show head iroha coat face_center surprised
    voice "audio/voice/01/YUK/10/IR/ir010.ogg"
    iroha "「えっ、三浦先輩がですか？ なにゆえ？」"

    show yumiko coat far_center annoyed
    with dissolve
    show head yumiko coat face_center annoyed
    voice "audio/voice/01/YUK/10/MIU/mxu005.ogg"
    yumiko "「別に理由とかなくない？ 体調やばいのにひとりとか普通にツラいじゃん。んだけ」"

    show iroha coat far_right annoyed
    with dissolve
    show head iroha coat face_right annoyed
    voice "audio/voice/01/YUK/10/IR/ir011.ogg"
    iroha "「んだけ、って……。出たよおかんムーブ。困るんですよね、急に劇場版三浦先輩になるの」"

    show yumiko coat far_left frown
    with dissolve
    show head yumiko coat face_left frown
    voice "audio/voice/01/YUK/10/MIU/mxu006.ogg"
    yumiko "「は？ なに、なんて？」"

    show iroha coat far_center vhappy
    with dissolve
    show head iroha coat face_center vhappy
    voice "audio/voice/01/YUK/10/IR/ir012.ogg"
    iroha "「なんでもないです♪」"

    show head hayama winter_coat face_center happy
    voice "audio/voice/01/YUK/10/HY/hy004.ogg"
    hayama "「ふっ……、優美子らしいな」"

    show yumiko coat far_center blush
    with dissolve
    show head yumiko coat face_center blush
    voice "audio/voice/01/YUK/10/MIU/mxu007.ogg"
    yumiko "「べ、別にそんなんじゃないけど……」"

    hide yumiko
    show iroha coat mid_center vhappy at kan_ch01_stand(960)
    with dissolve
    show head iroha coat face_center vhappy
    voice "audio/voice/01/YUK/10/IR/ir013.ogg"
    iroha "「あ！ はいはいはーい！ わたし！ わたし、行きます！」"

    show iroha coat mid_center happy
    with dissolve
    show head iroha coat face_center happy
    voice "audio/voice/01/YUK/10/IR/ir014.ogg"
    iroha "「わたしも雪ノ下先輩のこと心配ですし、雪ノ下先輩についていきます。いいですよね？ ね？」"

    hide head
    voice "audio/voice/01/YUK/10/YUK/yuk016.ogg"
    yukino "「え、ええ……。構わないけれど……。ごめんなさい、世話をかけるわね」"

    show iroha coat mid_center vhappy
    with dissolve
    show head iroha coat face_center vhappy
    voice "audio/voice/01/YUK/10/IR/ir015.ogg"
    iroha "「いえいえ〜」"

    hide iroha
    show hayama winter_coat far_center happy at kan_ch01_stand(759) zorder 3
    show yumiko coat far_center happy at kan_ch01_stand(1161) zorder 2
    show ebina coat far_center happy at kan_ch01_stand(300) zorder 1
    show tobe coat far_center happy at kan_ch01_stand(1620) zorder 0
    with dissolve
    show head hayama winter_coat face_center happy
    voice "audio/voice/01/YUK/10/HY/hy005.ogg"
    hayama "「……いろは。ありがとう。雪ノ下さんのことをよろしく頼む」"

    show head iroha coat face_right vhappy
    voice "audio/voice/01/YUK/10/IR/ir016.ogg"
    iroha "「はーい！」"

    show head yumiko coat face_center happy
    voice "audio/voice/01/YUK/10/MIU/mxu008.ogg"
    yumiko "「なんかあったら連絡してくれていいから」"

    show head ebina coat face_center happy
    voice "audio/voice/01/YUK/10/EB/eb003.ogg"
    ebina "「わたしたちも結衣見かけたら連絡するね」"

    show head iroha coat face_center happy
    voice "audio/voice/01/YUK/10/IR/ir017.ogg"
    iroha "「はい、よろしくでーす。それじゃあ雪ノ下先輩、どっかわかりやすい場所行きましょうかぁ」"

    hide head
    voice "audio/voice/01/YUK/10/YUK/yuk017.ogg"
    yukino "「ええ。それじゃ、また」"

    show head hayama winter_coat face_center happy
    voice "audio/voice/01/YUK/10/HY/hy006.ogg"
    hayama "「ああ。気をつけて」"

    window auto hide
    play sound "audio/sfx/steps/se00_11_group_walking_away_2_ringing.ogg"
    hide hayama
    hide yumiko
    hide ebina
    hide tobe
    hide head
    with dissolve
    pause 7.0
    stop ambient fadeout 1.0
    hide hayama
    hide yumiko
    hide ebina
    hide tobe
    with dissolve
    hide head
    voice "audio/voice/01/YUK/10/YUK/yuk018.ogg"
    yukino "「よかったの？」"

    show iroha coat mid_center surprised at kan_ch01_stand(960) zorder 3
    with dissolve
    show head iroha coat face_center surprised
    voice "audio/voice/01/YUK/10/IR/ir018.ogg"
    iroha "「へ？ 何がです？」"

    hide head
    voice "audio/voice/01/YUK/10/YUK/yuk019.ogg"
    yukino "「あなた、葉山くんと一緒にいたかったんじゃ……」"

    show iroha coat mid_center happy
    with dissolve
    show head iroha coat face_center happy
    voice "audio/voice/01/YUK/10/IR/ir019.ogg"
    iroha "「あー……。まぁ、そうなんですけどー。でもだからこそ、あえてです！」"

    show iroha coat mid_left frown
    with dissolve
    show head iroha coat face_left frown
    voice "audio/voice/01/YUK/10/IR/ir020.ogg"
    iroha "「《葉山先輩と一緒にパレードを見たい……けどそれよりも、雪ノ下先輩の心配をする優しいわたし！》」"

    show iroha coat mid_left vhappy
    with dissolve
    show head iroha coat face_left vhappy
    voice "audio/voice/01/YUK/10/IR/ir021.ogg"
    iroha "「これですよ。かなり葉山先輩へのアピールになったはずです！ こういう搦め手も使っていかないと、葉山先輩は振り向かせられませんからね！」"

    hide head
    voice "audio/voice/01/YUK/10/YUK/yuk020.ogg"
    yukino "「……そう」"

    voice "audio/voice/01/YUK/10/YUK/yuk021.ogg"
    yukino "「ありがとう」"

    show iroha coat mid_left blush
    with dissolve
    show head iroha coat face_left blush
    voice "audio/voice/01/YUK/10/IR/ir022.ogg"
    iroha "「え、いや、だから、わたしはわたしのために雪ノ下先輩にくっついてきたんですから、別にお礼なんていいですってば」"

    show iroha coat mid_center happy
    with dissolve
    show head iroha coat face_center happy
    voice "audio/voice/01/YUK/10/IR/ir023.ogg"
    iroha "「それにしてもあのふたり、一体どこいるんですかねー？」"

    hide head
    voice "audio/voice/01/YUK/10/YUK/yuk022.ogg"
    yukino "「パレードがもうすぐ始まるから、この近くにいるとは思うのだけれど……」"

    voice "audio/voice/01/YUK/10/YUK/yuk023.ogg"
    yukino "「少し歩いて探してみましょうか」"

    show iroha coat mid_center vhappy
    with dissolve
    show head iroha coat face_center vhappy
    voice "audio/voice/01/YUK/10/IR/ir024.ogg"
    iroha "「了解でーす」"

    play ambient "audio/sfx/steps/se00_18l_walking_long_1_ringing_loop.ogg" loop
    window auto hide
    scene black
    with wipe_left_soft
    pause 0.4
    scene bg sky evening
    with wipe_left_soft
    show head iroha coat face_left worried
    voice "audio/voice/01/YUK/10/IR/ir025.ogg"
    iroha "「んー……なかなか見つかりませんねぇ……」"

    hide head
    voice "audio/voice/01/YUK/10/YUK/yuk024.ogg"
    yukino "「そうね……。返信もまだないし……」"

    voice "audio/voice/01/YUK/10/YUK/yuk025.ogg"
    yukino "「まぁ、取材、素材収集という観点からすると、このまま合流しないというのも手なのよね。パレードを別地点から撮影できるわけだから」"

    show head iroha coat face_left vhappy
    voice "audio/voice/01/YUK/10/IR/ir026.ogg"
    iroha "「ストイックですねぇ」"

    show head iroha coat face_left happy
    voice "audio/voice/01/YUK/10/IR/ir027.ogg"
    iroha "「確かにそうかもですけど、せっかくランド来てるし、合流できたほうがいいと思いますけどね。こういう機会でもないと、あの人、外に出てこな……」"

    show head iroha coat face_left frown
    voice "audio/voice/01/YUK/10/IR/ir028.ogg"
    iroha "「……ん？」"

    show head iroha coat face_center surprised
    voice "audio/voice/01/YUK/10/IR/ir029.ogg"
    iroha "「あっ！」"

    stop ambient fadeout 0.5
    window auto hide
    pause 0.6
    scene bg theme_park_street evening
    show iroha coat mid_center surprised at kan_ch01_stand(960) zorder 3
    with dissolve
    hide head
    voice "audio/voice/01/YUK/10/YUK/yuk026.ogg"
    yukino "「一色さん？ どうかした？」"

    voice "audio/voice/01/YUK/10/YUK/yuk027.ogg"
    yukino "「向こうに何か……」"

    show iroha coat near_center surprised
    with dissolve
    show head iroha coat face_center surprised
    voice "audio/voice/01/YUK/10/IR/ir030.ogg"
    iroha "「あぁ、や、ちょ！ 今はダメです！」"

    window auto hide
    hide head
    scene ev yui_sunset d
    with Dissolve(0.2)
    pause 0.5
    show ev yui_sunset d at kan_cam_pan(1.0, 0, 0, 0.25, -2880, -1620, 1.2)
    pause 0.7
    scene black
    with Dissolve(0.5)
    hide head
    voice "audio/voice/01/YUK/10/YUK/yuk028.ogg"
    yukino "「……っ」"

    "目の前に広がる光景に、私は思わず言葉を失った。"

    show head iroha coat face_left sad
    voice "audio/voice/01/YUK/10/IR/ir031.ogg"
    iroha "「あぁ〜……」"

    hide head
    "ひと組の男女が、仲睦まじそうに並んで写真を撮っている。"

    "あれは……。"

    play music "audio/bgm/bgm66_all_i_can_do_is_wish_loop.ogg"
    window auto hide
    pause 0.5
    scene bg theme_park_street evening
    show iroha coat near_left sad at kan_ch01_stand(960) zorder 3
    with Dissolve(0.5)
    voice "audio/voice/01/YUK/10/YUK/yuk029.ogg"
    yukino "「……行きましょう、一色さん」"

    show iroha coat near_center surprised
    with dissolve
    show head iroha coat face_center surprised
    voice "audio/voice/01/YUK/10/IR/ir032.ogg"
    iroha "「あ、ちょっ、雪ノ下先輩！？」"

    window auto hide
    pause 0.1
    scene black
    with wipe_left_soft
    hide head
    pause 0.4
    "気がつけば、私は彼らに背を向けていた。"

    window auto hide
    pause 0.6
    scene ev yui_sunset d
    with Dissolve(1.0)
    "けれど、どれだけ目を背けても、密やかに肩を寄せ合い睦言を囁き交わすような彼と彼女の姿が、目に焼き付いて離れない。"

    "彼のほうは、ぎこちないながらも、精いっぱい口角を上げて、あの不器用でへたくそな微笑を浮かべていた。"

    "そして……。"

    "彼にそっと身を寄せている彼女の笑顔は、普段見慣れたものとはまるで違っていた。"

    "とても綺麗で、夢見心地で……幸せそうだった。"

    "それが、私を動揺させた。"

    "彼女のその笑顔には、彼への秘めたる想いが溢れ出ていた。"

    window auto hide
    pause 0.2
    scene black
    with Dissolve(0.8)
    pause 0.3
    "……いいえ、本当は。"

    "ずっと前から気付いていた。"

    "彼女の想いは、知っていた。本人から言われなくても、ずっと前から、わかっていた。"

    "だから、その時が来たら、素直に祝福しようと思っていた。"

    "私は、彼女に幸せになってほしいから。"

    "それなのに……。"

    window auto hide
    pause 0.5
    scene ev yukino_sunset a
    with Dissolve(0.8)
    pause 1.0
    scene ev yukino_sunset a
    with dissolve
    voice "audio/voice/01/YUK/10/YUK/yuk030.ogg"
    yukino "「…………」"

    "胸がはち切れそうなくらい、苦しい。"

    "心臓の鼓動に合わせて、疼痛がじくじくと全身を巡る。"

    yukino "（……わかってる）"

    "認めたくなかった。ただの気の迷いなんだと、そう言い聞かせていた。"

    "けれど、さっきの光景を見て、認めざるを得なくなった。"

    "自分の気持ちを。彼に対する想いを。"

    "この苦しみと痛みは、その裏返しだ。"

    yukino "（でも、それを自覚したところで……私は……）"

    "今、ふたりの元に行くことなんて、できない。できるはずがない。"

    "私が私の気持ちに準ずることは、彼女の幸せを奪うのと同義だ。"

    "それを私は望まない。"

    "そして、彼の幸せも思えばこそ、きっと彼女こそが相応しい。"

    window auto hide
    pause 0.2
    scene black
    with Dissolve(0.8)
    pause 0.3
    "だから……私はふたりの世界から目を逸らす。"

    "淡く芽生えた想いは、胸の奥底、小さな小さなビロード張りの箱にしまい込む。"

    "誰にも取り出せないよう、綺麗なショーウインドウに飾って、鍵を掛ける。"

    "いずれ、朽ちて色褪せ、消えるまで。"

    "——いつか、その選択を悔やむとしても。"

    window auto hide
    stop music fadeout 1.5
    scene black
    with dissolve
    pause 2.0
    return
