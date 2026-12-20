# Service Club room, after the marathon, up to the club news.
label ch00_common_01_clubroom:
    stop music fadeout 1.5
    scene bg clubroom day with Fade(1.0, 2.3, 1.7)
    "寒空の下で行われたマラソン大会から、数日が経った。"
    "「葉山の文理選択を確かめる」という依頼も片付いて、奉仕部の部室には穏やかな空気が流れている。"

    window auto hide dissolve
    play music "audio/bgm/bgm61_whoever_has_fun_wins_loop.ogg"
    pause 1.0
    show yukino school_uniform mid_right pout with dissolve
    show head yukino school_uniform face_right pout
    voice "audio/voice/00/CMM/01/YUK/yuk000.ogg"
    yukino "「比企谷くん、紅茶のおかわりは？」"

    hide head
    voice "audio/voice/00/CMM/01/HA/ha012.ogg"
    hachiman "「ん、ああ、悪い。もらえるか」"

    show head yukino school_uniform face_right pout
    voice "audio/voice/00/CMM/01/YUK/yuk001.ogg"
    yukino "「ええ」"

    window auto hide dissolve
    hide yukino with dissolve
    play sound "audio/sfx/interactions/se01_22_tea_pour.ogg"
    pause 3.4
    show yukino school_uniform mid_center pout with dissolve
    pause 0.7
    play sound "audio/sfx/interactions/se01_21_cup_set_down.ogg"
    pause 0.8
    show head yukino school_uniform face_center pout
    voice "audio/voice/00/CMM/01/YUK/yuk002.ogg"
    yukino "「はい、どうぞ」"

    hide head
    voice "audio/voice/00/CMM/01/HA/ha013.ogg"
    hachiman "「サンキュ」"

    scene ev clubroom_tea a with dissolve
    voice "audio/voice/00/CMM/01/YUI/yui000.ogg"
    yui "「でさー、駅前に新しいカフェができててー」"
    voice "audio/voice/00/CMM/01/IR/ir000.ogg"
    iroha "「あっ、そこ知ってます。内装とかすっごいお洒落ですよねー！」"
    voice "audio/voice/00/CMM/01/YUI/yui001.ogg"
    yui "「そうそう！ メニューもめっちゃあってさ、ティーカップとかお茶っ葉？ みたいなのとかも買えたりするの。いろはちゃん、今度一緒に行こうよ！」"
    voice "audio/voice/00/CMM/01/IR/ir001.ogg"
    iroha "「いいですねー！」"
    voice "audio/voice/00/CMM/01/YUI/yui002.ogg"
    yui "「ゆきのんも！」"
    voice "audio/voice/00/CMM/01/YUK/yuk003.ogg"
    yukino "「そうね。部室の茶葉も補充しようと思っていたところだし」"

    scene bg clubroom day at kan_cam(1.5, 13, 114)
    show yui school_uniform mid_center vhappy
    with dissolve
    show head yui school_uniform face_center vhappy
    voice "audio/voice/00/CMM/01/YUI/yui003.ogg"
    yui "「ヒッキーもね！」"

    hide head
    voice "audio/voice/00/CMM/01/HA/ha014.ogg"
    hachiman "「行けたら行くわ。前向きに検討しておく」"

    show head yui school_uniform face_center frown
    show yui mid_center frown with dissolve
    voice "audio/voice/00/CMM/01/YUI/yui004.ogg"
    yui "「それ絶対に行かないやつだし！」"

    show head iroha school_uniform face_center annoyed
    voice "audio/voice/00/CMM/01/IR/ir002.ogg"
    iroha "「めんどくさっ。え、この人めんどくさっ。そこ、行く行くから〜でよくないですか？ 社交辞令でいいですよ。別にこっちもマジで誘ってないんですし」"

    show head yui school_uniform face_right pout
    show yui mid_right pout with dissolve
    voice "audio/voice/00/CMM/01/YUI/yui005.ogg"
    yui "「マジで誘ってるよ！？」"

    scene ev clubroom_tea a with dissolve
    hide head
    voice "audio/voice/00/CMM/01/IR/ir003.ogg"
    iroha "「空気読んでくださいって話です」"
    voice "audio/voice/00/CMM/01/YUK/yuk004.ogg"
    yukino "「比企谷くんにその手のことを期待しても無駄よ。空気なんて吐いて吸うだけのものだと思っているのだから。最近のエアコンの方がまだ空気が読めるわ」"
    voice "audio/voice/00/CMM/01/YUI/yui006.ogg"
    yui "「辛辣すぎる！！」"
    voice "audio/voice/00/CMM/01/HA/ha015.ogg"
    hachiman "「最近のエアコン、AI搭載で勝手に温度調節とかするもんな。実際、俺より空気読めるかもしれん」"
    voice "audio/voice/00/CMM/01/YUI/yui007.ogg"
    yui "「こっちはノーダメすぎる！！」"

    scene ev clubroom_tea b with dissolve
    voice "audio/voice/00/CMM/01/IR/ir004.ogg"
    iroha "「でも、実際エアコンより空気読めない人いますよね。夏場、こっちがストール羽織って冷房寒いアピールしてるのに、限界まで温度下げようとする男子」"
    voice "audio/voice/00/CMM/01/HA/ha016.ogg"
    hachiman "「それな。や、俺も小町とめっちゃ言い争いになる」"
    voice "audio/voice/00/CMM/01/IR/ir005.ogg"
    iroha "「小町？ 誰ですか？ お米？」"
    voice "audio/voice/00/CMM/01/HA/ha017.ogg"
    hachiman "「お米じゃねぇよ」"
    voice "audio/voice/00/CMM/01/YUI/yui008.ogg"
    yui "「あ、小町ちゃんはね、ヒッキーの妹」"

    scene ev clubroom_tea a with dissolve
    voice "audio/voice/00/CMM/01/YUK/yuk005.ogg"
    yukino "「順調にいけば、来年には私たちの後輩になるわね」"
    voice "audio/voice/00/CMM/01/IR/ir006.ogg"
    iroha "「はぁ、そうですか。先輩の妹かぁ〜。……大変そうですね」"
    voice "audio/voice/00/CMM/01/HA/ha018.ogg"
    hachiman "「そうなんだよ、ちょうど受験生だし、難しい年ごろだし……」"
    voice "audio/voice/00/CMM/01/IR/ir007.ogg"
    iroha "「いえ、先輩と暮らすとかちょっと大変そうだなと……」"
    voice "audio/voice/00/CMM/01/HA/ha019.ogg"
    hachiman "「おっと、予想外の角度から放り込んできたねぇ……。こいつ、いいスライダーもってんなぁ……」"
    voice "audio/voice/00/CMM/01/YUK/yuk006.ogg"
    yukino "「そうね……。確かに、一緒に暮らすとなると……」"
    voice "audio/voice/00/CMM/01/YUI/yui009.ogg"
    yui "「あー、うん……」"
    voice "audio/voice/00/CMM/01/IR/ir008.ogg"
    iroha "「ですよね！ こんなだいぶアレでかなりアレな、ついでに空気読めない人……」"
    voice "audio/voice/00/CMM/01/HA/ha020.ogg"
    hachiman "「待て待て。違うぞ、俺はちゃんと空気読んでる。さっきもそうだ」"

    scene ev clubroom_tea b with dissolve
    voice "audio/voice/00/CMM/01/IR/ir009.ogg"
    iroha "「え〜？ ほんとにござるか〜？」"
    voice "audio/voice/00/CMM/01/HA/ha021.ogg"
    hachiman "「え、だってそのカフェ、すごくお洒落なんでしょ？ 俺はいかないほうが良くない？ 雰囲気って大事じゃない？」"
    voice "audio/voice/00/CMM/01/IR/ir010.ogg"
    iroha "「あ、すごい。ちゃんと空気読めてるじゃないですか」"
    voice "audio/voice/00/CMM/01/HA/ha022.ogg"
    hachiman "「だろ？」"
    voice "audio/voice/00/CMM/01/YUI/yui010.ogg"
    yui "「得意げなのおかしいから！ 別にヒッキーがいても店の雰囲気おかしくならないし……」"

    scene ev clubroom_tea a with dissolve
    voice "audio/voice/00/CMM/01/YUK/yuk007.ogg"
    yukino "「そうよ。誰もあなたのことなんて気にしないわ」"
    voice "audio/voice/00/CMM/01/HA/ha023.ogg"
    hachiman "「言い方棘あるぅ〜……。けどまぁそうか。気にしないか」"
    voice "audio/voice/00/CMM/01/YUK/yuk008.ogg"
    yukino "「ええ。きっとあなたをそっとしておいてくれるし、『いらっしゃいませ』だって言われないし、注文も聞きに来ないわ」"
    voice "audio/voice/00/CMM/01/HA/ha024.ogg"
    hachiman "「それはもう店側から拒否られちゃってんだよなぁ……」"
    voice "audio/voice/00/CMM/01/HA/ha025.ogg"
    hachiman "「いやまぁ別にいいけど。俺みたいなのは家のコタツで出涸らしの緑茶でも啜ってるほうが性に合う。ていうか、オサレ喫茶よりそっちのほうが断然いい」"

    scene ev clubroom_tea a at kan_cam(1.5, 547, 47) with dissolve
    voice "audio/voice/00/CMM/01/YUI/yui011.ogg"
    yui "「あはは……でも気持ちはわからなくないかも……。コタツって一度入ったら、なかなか抜け出せないよね。ぬくぬくで」"
    voice "audio/voice/00/CMM/01/IR/ir011.ogg"
    iroha "「確かに。ゴロゴロしながらスマホいじるのもいいですしね〜」"
    voice "audio/voice/00/CMM/01/HA/ha026.ogg"
    hachiman "「だろ？ コタツは最強だ。冬場に限って言えば、コタツ喫茶を出店すればオサレ喫茶を駆逐できるぞ」"
    voice "audio/voice/00/CMM/01/YUK/yuk009.ogg"
    yukino "「また馬鹿げたことを……」"
    voice "audio/voice/00/CMM/01/HA/ha027.ogg"
    hachiman "「あながち馬鹿にもできないと思うがな。コタツ最強説の根拠は他にもあるし」"
    voice "audio/voice/00/CMM/01/YUI/yui012.ogg"
    yui "「たとえば？」"
    voice "audio/voice/00/CMM/01/HA/ha028.ogg"
    hachiman "「コタツには猫も寄ってくる」"

    scene ev clubroom_tea a with dissolve
    voice "audio/voice/00/CMM/01/YUK/yuk010.ogg"
    yukino "「最強だわ」"
    voice "audio/voice/00/CMM/01/YUI/yui013.ogg"
    yui "「あっさり説得された！？」"
    voice "audio/voice/00/CMM/01/YUK/yuk011.ogg"
    yukino "「コタツの中の猫を足裏でこねるもよし、膝の上で愛でるもよし……ふふ」"
    hachiman "（雪ノ下は猫大好きフリスキーだからなぁ）"
    voice "audio/voice/00/CMM/01/IR/ir012.ogg"
    iroha "「コタツもいいですけどー、お洒落な店も押さえておかないと、いざって時に困りますよ？」"
    voice "audio/voice/00/CMM/01/YUI/yui014.ogg"
    yui "「確かに！ 困るよー？」"

    scene ev clubroom_tea b with dissolve
    voice "audio/voice/00/CMM/01/HA/ha030.ogg"
    hachiman "「別に困らねぇだろ。災害時に押さえとくべきなのは避難場所と連絡手段と——」"
    voice "audio/voice/00/CMM/01/YUI/yui015.ogg"
    yui "「いや、今言ってる《いざって時》ってそうじゃないし……」"
    voice "audio/voice/00/CMM/01/IR/ir013.ogg"
    iroha "「ハァ……。でた、クソみたいなすっとぼけ。先輩ってほんとアレですよね。なんていうか、甲斐性なし？」"
    voice "audio/voice/00/CMM/01/HA/ha031.ogg"
    hachiman "「甲斐性なしか。満更でもないな。俺、養われたい側の人間だし。むしろ褒め言葉まである」"

    scene ev clubroom_tea a with dissolve
    voice "audio/voice/00/CMM/01/YUK/yuk012.ogg"
    yukino "「だそうよ、一色さん？ もっとクズだのゴミだのヒキガヤクンだの褒めてあげて」"
    voice "audio/voice/00/CMM/01/HA/ha032.ogg"
    hachiman "「人の名前を悪口扱いしないでくれる？」"

    scene bg clubroom day
    show iroha school_uniform mid_left sad
    with dissolve
    show head iroha school_uniform face_left sad
    voice "audio/voice/00/CMM/01/IR/ir014.ogg"
    iroha "「まぁ、先輩ですしね……」"
    hide head
    hachiman "（先輩DEATH死ね！ に聞こえる……。二回死んじゃうよぉ〜）"

    show head iroha school_uniform face_center sad
    show iroha mid_center sad with dissolve
    voice "audio/voice/00/CMM/01/IR/ir015.ogg"
    iroha "「この前のマラソン大会でも、ほぼビリでしたし、なんかボロボロで汚かったですし……」"

    hide head
    voice "audio/voice/00/CMM/01/HA/ha034.ogg"
    hachiman "「いやそれは葉山の件があってだな……」"

    show head iroha school_uniform face_center happy
    show iroha mid_center happy with dissolve
    voice "audio/voice/00/CMM/01/IR/ir016.ogg"
    iroha "「わたし、応援してたんですよ？」"

    hide head
    voice "audio/voice/00/CMM/01/HA/ha035.ogg"
    hachiman "「そうね、葉山のついでにね……」"

    show head iroha school_uniform face_left worried
    show iroha mid_left worried with dissolve
    voice "audio/voice/00/CMM/01/IR/ir017.ogg"
    iroha "「まぁ、そうですけど……。でも、ちゃんと応援はしてました。だから、……もうちょっと格好つけようとしてほしかったです」"

    hide head
    voice "audio/voice/00/CMM/01/HA/ha036.ogg"
    hachiman "「お、おう……なんか、ごめんね……？」"

    scene ev clubroom_tea b with dissolve
    voice "audio/voice/00/CMM/01/YUI/yui016.ogg"
    yui "「結構、かっこよかったと思うけどな……」"
    voice "audio/voice/00/CMM/01/HA/ha037.ogg"
    hachiman "「え」"
    voice "audio/voice/00/CMM/01/YUI/yui017.ogg"
    yui "「あ！ あれは、あれでね！ その、頑張ってる感がね！ ボロボロで汚くて……ヒッキーらしいっていうか！」"
    voice "audio/voice/00/CMM/01/HA/ha038.ogg"
    hachiman "「俺らしさとは……」"

    scene ev clubroom_tea a with dissolve
    voice "audio/voice/00/CMM/01/YUK/yuk013.ogg"
    yukino "「あれだけボロボロだと、あなた自身の澱んだ目やそこはかとないみすぼらしさも目立たなくなるものね」"
    voice "audio/voice/00/CMM/01/HA/ha039.ogg"
    hachiman "「ふたりしてフォローになってないんだよなぁ……」"
    voice "audio/voice/00/CMM/01/YUK/yuk014.ogg"
    yukino "「……けれど、どんなに泥臭くても、汚くても、最後には何とかしてしまうんだから、……一応、格好はついているのよね」"
    voice "audio/voice/00/CMM/01/HA/ha040.ogg"
    hachiman "「お、おう……」"
    voice "audio/voice/00/CMM/01/YUK/yuk015.ogg"
    yukino "「だから、その……、とりあえず、ご苦労さま」"
    voice "audio/voice/00/CMM/01/HA/ha041.ogg"
    hachiman "「……どうも」"
    voice "audio/voice/00/CMM/01/IR/ir018.ogg"
    iroha "「……え、なんですかこの流れ。これだと、わたしがつまんないイチャモンつけたみたいになってません？」"
    voice "audio/voice/00/CMM/01/YUK/yuk016.ogg"
    yukino "「あら、そんなことないでしょう。比企谷くんはボロボロで汚い……とてもいい指摘だったわ」"
    voice "audio/voice/00/CMM/01/HA/ha042.ogg"
    hachiman "「全然よくねぇよ……。まぁでも、ついでとはいえ、あの時応援してくれたのは素直にありがたかったわ」"

    scene bg clubroom day
    show iroha school_uniform mid_right surprised
    with dissolve
    show head iroha school_uniform face_right surprised
    voice "audio/voice/00/CMM/01/IR/ir019.ogg"
    iroha "「へ？」"

    hide head
    voice "audio/voice/00/CMM/01/HA/ha043.ogg"
    hachiman "「次また応援されるようなことがあったら、格好つけられるように善処する」"

    show head iroha school_uniform face_right annoyed
    show iroha mid_right annoyed with dissolve
    voice "audio/voice/00/CMM/01/IR/ir020.ogg"
    iroha "「……な、ならいいんです！ まぁ、先輩が善処するっていう時はだいたいしないと思いますけど！」"

    hide head
    voice "audio/voice/00/CMM/01/HA/ha044.ogg"
    hachiman "「よくわかってるな」"

    show head iroha school_uniform face_right happy
    show iroha mid_right happy with dissolve
    voice "audio/voice/00/CMM/01/IR/ir021.ogg"
    iroha "「けど、それでいいかもですね。先輩、下手に格好つけると、気持ち悪くなりますもんね」"

    hide head
    voice "audio/voice/00/CMM/01/HA/ha045.ogg"
    hachiman "「よくわかってるな……」"

    show head iroha school_uniform face_center happy
    show iroha mid_center happy with dissolve
    voice "audio/voice/00/CMM/01/IR/ir022.ogg"
    iroha "「次からは期待しないで応援することにします」"

    hide head
    voice "audio/voice/00/CMM/01/HA/ha046.ogg"
    hachiman "「あぁ、そうしてくれ」"

    stop music fadeout 1.0
    pause 2.0
    scene bg clubroom day at kan_cam(2.0, 350, 180)
    show iroha school_uniform near_center happy
    with Dissolve(1.0)
    voice "audio/voice/00/CMM/01/HA/ha047.ogg"
    hachiman "「そういや一色さぁ……、君、なんでいるの？」"

    play music "audio/bgm/bgm41_peaceful_days_are_precious_loop.ogg"
    show iroha near_center surprised with dissolve
    show head iroha school_uniform face_center surprised
    voice "audio/voice/00/CMM/01/IR/ir023.ogg"
    iroha "「え、今更ですか？」"

    hide head
    voice "audio/voice/00/CMM/01/HA/ha048.ogg"
    hachiman "「まぁ、生徒会が暇すぎてこっちに来たんだろうけど」"

    show head iroha school_uniform face_center worried
    show iroha near_center worried with dissolve
    voice "audio/voice/00/CMM/01/IR/ir024.ogg"
    iroha "「それもありますけど……それだけじゃなくてですね。実はみなさんにお話が……」"

    scene bg clubroom day
    show iroha school_uniform mid_center worried at kan_left3
    show yui school_uniform mid_center happy
    show yukino school_uniform mid_left pout at kan_right3
    with dissolve
    show head yukino school_uniform face_left pout
    voice "audio/voice/00/CMM/01/YUK/yuk017.ogg"
    yukino "「また依頼かしら？」"

    show head iroha school_uniform face_left sad
    show iroha mid_left sad at kan_left3 with dissolve
    voice "audio/voice/00/CMM/01/IR/ir025.ogg"
    iroha "「いえ、依頼っていうわけじゃ……」"

    show head yui school_uniform face_center vhappy
    show yui mid_center vhappy with dissolve
    voice "audio/voice/00/CMM/01/YUI/yui018.ogg"
    yui "「あ、女子だけのほうが話しやすいことだったりする？ ちょっとヒッキーにいなくなってもらう？」"

    hide head
    voice "audio/voice/00/CMM/01/HA/ha049.ogg"
    hachiman "「言い方。言い方が怖ぇよ……」"

    show head iroha school_uniform face_left worried
    show iroha mid_left worried at kan_left3 with dissolve
    voice "audio/voice/00/CMM/01/IR/ir026.ogg"
    iroha "「あ、いえ、先輩にも聞いてもらわなくちゃいけないことです。……ただちょっと……」"

    hide head
    voice "audio/voice/00/CMM/01/HA/ha050.ogg"
    hachiman "「……一色」"
    voice "audio/voice/00/CMM/01/HA/ha051.ogg"
    hachiman "「面倒事は嫌だが、ほんっとうに嫌だが。……もったいぶらずに言ってくれ。ちゃんと聞くから」"

    show head iroha school_uniform face_center sad
    show iroha mid_center sad at kan_left3 with dissolve
    voice "audio/voice/00/CMM/01/IR/ir027.ogg"
    iroha "「……はい、わかりました。じゃあ言いますね」"

    stop music fadeout 1.0
    pause 1.3
    scene bg clubroom day at kan_cam(2.0, 350, 180)
    show iroha school_uniform near_center worried
    with Dissolve(1.0)
    show head iroha school_uniform face_center worried
    voice "audio/voice/00/CMM/01/IR/ir028.ogg"
    iroha "「奉仕部、なくなるそうです」"

    play music "audio/bgm/bgm64_escaping_reality_loop.ogg"
    hide head
    voice "audio/voice/00/CMM/01/HA/ha052.ogg"
    hachiman "「…………は？」"

    scene bg clubroom day at kan_cam(1.5, 13, 115)
    show yui school_uniform mid_right pout at kan_left2
    show yukino school_uniform mid_left frown at kan_right2
    with dissolve
    show head yukino school_uniform face_left frown
    voice "audio/voice/00/CMM/01/YUK/yuk018.ogg"
    yukino "「え……？」"

    show head yui school_uniform face_right surprised
    show yui mid_right surprised at kan_left2 with dissolve
    voice "audio/voice/00/CMM/01/YUI/yui019.ogg"
    yui "「ええええええええっ！？」"
    return
