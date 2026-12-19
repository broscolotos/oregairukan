# ch00_common_01 (og3_00com01)
label ch00_common_01:
    window auto hide
    stop music
    scene bg hachiman_room night with Fade(0.5, 1.0, 0.5)

    window auto show Dissolve(time=0.2)
    play sound "audio/sfx/interactions/se01_07_page_turn.ogg"
    $renpy.pause(delay=.5, hard=False)
    voice "audio/voice/00/CMM/01/HA/ha000.ogg"
    hachiman "「…………」"
    
    play audio "audio/sfx/doors/se04_13_door_knock.ogg"
    $renpy.pause(delay=.25)
    show head komachi home with dissolve
    voice "audio/voice/00/CMM/01/KO/ko000.ogg"
    komachi "「お兄ちゃん、入るよー？」"

    window auto hide dissolve
    pause 1
    play music "audio/bgm/bgm61_whoever_has_fun_wins_loop.ogg"
    show komachi home mid_left with moveinright_dissolve
    pause 0.5

    hide head
    voice "audio/voice/00/CMM/01/HA/ha001.ogg"
    hachiman "「おう。どしたー、小町？」"

    show head komachi home angry
    show komachi mid_center angry with dissolve
    voice "audio/voice/00/CMM/01/KO/ko001.ogg"
    komachi "「引越の荷造りの調子はどうかと思って……、全然終わってないじゃん。明日には引越業者さん来るんだよ？」"


    hide head
    voice "audio/voice/00/CMM/01/HA/ha002.ogg"
    hachiman "「それはわかってるんだが……。違うんだ小町」"

    show komachi mid_left frown with dissolve
    show head komachi home face_left frown
    voice "audio/voice/00/CMM/01/KO/ko002.ogg"
    komachi "「何が？」"

    hide head
    voice "audio/voice/00/CMM/01/HA/ha003.ogg"
    hachiman "「ほら、あれだよ。掃除中とかテスト前とかになると、急に昔読んだ本を読み返したくなったり、ゲームしたくなったり、散歩に行きたくなるだろ？」"

    show komachi mid_left unimpressed with dissolve
    show head komachi home face_left unimpressed
    voice "audio/voice/00/CMM/01/KO/ko003.ogg"
    komachi "「気持ちはわかるけど、それはただの現実逃避だよ、お兄ちゃん……。あと、サボってたって自白してるよ」"

    hide head
    voice "audio/voice/00/CMM/01/HA/ha004.ogg"
    hachiman "「サボってたわけじゃない。休憩だ。何事も休息は必要だからな」"

    show komachi mid_center with dissolve
    show head komachi home face_center unimpressed
    voice "audio/voice/00/CMM/01/KO/ko004.ogg"
    komachi "「はぁ〜……お兄ちゃん。もうすぐ大学生になるんだし、いい加減その素直に認められないムーブ、治したほうが良いよ。みっともない」"

    hide head
    voice "audio/voice/00/CMM/01/HA/ha005.ogg"
    hachiman "「お、おぅ……。え、辛辣じゃない？」"

    show komachi angry with dissolve
    show head komachi home face_center angry
    voice "audio/voice/00/CMM/01/KO/ko005.ogg"
    komachi "「お兄ちゃんのためを思って言ってるんだよ。これからひとり暮らしなんだし、今までみたいに小町が近くでフォローしてあげられないからね」"

    show komachi happy with dissolve
    show head komachi home
    voice "audio/voice/00/CMM/01/KO/ko006.ogg"
    komachi "「それに放っておくと自炊するのめんどくさがって、カップラーメンばかりの生活を送ってそうだし……。心配だから時々様子を見に行ってあげる。あっ、今の小町的にポイント高い！」"

    hide head
    voice "audio/voice/00/CMM/01/HA/ha006.ogg"
    hachiman "「高くない高くない。でも通い妻ならぬ通い妹か……。いいな、是非頼む」"

    show head komachi home
    voice "audio/voice/00/CMM/01/KO/ko007.ogg"
    komachi "「………………。はぁ」"

    hide head
    voice "audio/voice/00/CMM/01/HA/ha007.ogg"
    hachiman "「おい、無言やめろ無言。ため息もやめて？ いいじゃない、お兄ちゃんらしいお茶目な冗談じゃない……」"

    show head komachi home
    voice "audio/voice/00/CMM/01/KO/ko008.ogg"
    komachi "「まぁもうなんでもいいけど……。で、何読んでたの？」"

    hide head
    voice "audio/voice/00/CMM/01/HA/ha008.ogg"
    hachiman "「ん？ まぁ読んでたっていうか……卒業アルバム見てたんだよ」"
    show head komachi home
    voice "audio/voice/00/CMM/01/KO/ko009.ogg"
    komachi "「えっ、学校なんてのは社会の縮図だとか言ってひねくれてたあのお兄ちゃんが！？ うぅ、やっとお兄ちゃんにも人の心が芽生えたんだね……！」"

    hide head
    voice "audio/voice/00/CMM/01/HA/ha009.ogg"
    hachiman "「ちょっと？ 今まで人間じゃなかったみたいな言い方やめてもらえる？」"
    show head komachi home
    voice "audio/voice/00/CMM/01/KO/ko010.ogg"
    komachi "「でもそっか……。お兄ちゃんが珍しく見返すくらいには、良い高校生活だったんだね」"

    hide head
    voice "audio/voice/00/CMM/01/HA/ha010.ogg"
    hachiman "「…………」"
    "言われて、そっとアルバムに目を落とす。"
    "部活動ごとの集合写真が載っているページ。その最後に「奉仕部」の——俺、雪ノ下、由比ヶ浜、3人の——写真が貼られていた。"
    "いつもの部室、いつものメンツが写っているだけの何気ない1枚のはずなのに、胸の中にひと言では言い表せない感情が湧き上がってくる。"
    "もうあの場所に戻ることも、同じ時間を過ごすことも、3人の間にあった《何か》を共有することもできない。"
    "それでも、不思議と後悔や悲しみはない。"

    scene black with dissolve
    "むしろ卒業してからまだ1ヶ月も経っていないのに、懐かしさすら込み上げてくる。"
    "奉仕部で過ごした二年足らず。あの3人が集まった意味は確かにそこにあった。"
    "そして今は、俺の中でかけがえのない思い出へと形を変えている。"
    "少なくとも、中学までは見返そうとも思わなかった卒業アルバムを、こうして自ら開くくらいには……。"

    # CLUB SCENE
    scene bg sky night with dissolve
    voice "audio/voice/00/CMM/01/HA/ha011.ogg"
    hachiman "「……まぁ、案外悪くはなかったな」"

    scene bg clubroom day
    "寒空の下で行われたマラソン大会から、数日が経った。"
    "「葉山の文理選択を確かめる」という依頼も片付いて、奉仕部の部室には穏やかな空気が流れている。"
    show head yukino school_uniform
    voice "audio/voice/00/CMM/01/YUK/yuk000.ogg"
    yukino "「比企谷くん、紅茶のおかわりは？」"

    hide head
    voice "audio/voice/00/CMM/01/HA/ha012.ogg"
    hachiman "「ん、ああ、悪い。もらえるか」"
    show head yukino school_uniform
    voice "audio/voice/00/CMM/01/YUK/yuk001.ogg"
    yukino "「ええ」"
    voice "audio/voice/00/CMM/01/YUK/yuk002.ogg"
    yukino "「はい、どうぞ」"
    hide head
    voice "audio/voice/00/CMM/01/HA/ha013.ogg"
    hachiman "「サンキュ」"

    scene ev clubroom_tea a with dissolve
    show head yui school_uniform
    voice "audio/voice/00/CMM/01/YUI/yui000.ogg"
    yui "「でさー、駅前に新しいカフェができててー」"
    show head iroha school_uniform
    voice "audio/voice/00/CMM/01/IR/ir000.ogg"
    iroha "「あっ、そこ知ってます。内装とかすっごいお洒落ですよねー！」"
    show head yui school_uniform
    voice "audio/voice/00/CMM/01/YUI/yui001.ogg"
    yui "「そうそう！ メニューもめっちゃあってさ、ティーカップとかお茶っ葉？ みたいなのとかも買えたりするの。いろはちゃん、今度一緒に行こうよ！」"
    show head iroha school_uniform
    voice "audio/voice/00/CMM/01/IR/ir001.ogg"
    iroha "「いいですねー！」"
    show head yui school_uniform
    voice "audio/voice/00/CMM/01/YUI/yui002.ogg"
    yui "「ゆきのんも！」"
    show head yukino school_uniform
    voice "audio/voice/00/CMM/01/YUK/yuk003.ogg"
    yukino "「そうね。部室の茶葉も補充しようと思っていたところだし」"

    scene bg clubroom day with dissolve
    show head yui school_uniform
    voice "audio/voice/00/CMM/01/YUI/yui003.ogg"
    yui "「ヒッキーもね！」"
    hide head
    voice "audio/voice/00/CMM/01/HA/ha014.ogg"
    hachiman "「行けたら行くわ。前向きに検討しておく」"
    show head yui school_uniform
    voice "audio/voice/00/CMM/01/YUI/yui004.ogg"
    yui "「それ絶対に行かないやつだし！」"
    show head iroha school_uniform
    voice "audio/voice/00/CMM/01/IR/ir002.ogg"
    iroha "「めんどくさっ。え、この人めんどくさっ。そこ、行く行くから〜でよくないですか？ 社交辞令でいいですよ。別にこっちもマジで誘ってないんですし」"
    show head yui school_uniform
    voice "audio/voice/00/CMM/01/YUI/yui005.ogg"
    yui "「マジで誘ってるよ！？」"

    scene ev clubroom_tea a with dissolve
    show head iroha school_uniform
    voice "audio/voice/00/CMM/01/IR/ir003.ogg"
    iroha "「空気読んでくださいって話です」"
    show head yukino school_uniform
    voice "audio/voice/00/CMM/01/YUK/yuk004.ogg"
    yukino "「比企谷くんにその手のことを期待しても無駄よ。空気なんて吐いて吸うだけのものだと思っているのだから。最近のエアコンの方がまだ空気が読めるわ」"
    show head yui school_uniform
    voice "audio/voice/00/CMM/01/YUI/yui006.ogg"
    yui "「辛辣すぎる！！」"
    hide head
    voice "audio/voice/00/CMM/01/HA/ha015.ogg"
    hachiman "「最近のエアコン、AI搭載で勝手に温度調節とかするもんな。実際、俺より空気読めるかもしれん」"
    show head yui school_uniform
    voice "audio/voice/00/CMM/01/YUI/yui007.ogg"
    yui "「こっちはノーダメすぎる！！」"

    scene ev clubroom_tea b with dissolve
    show head iroha school_uniform
    voice "audio/voice/00/CMM/01/IR/ir004.ogg"
    iroha "「でも、実際エアコンより空気読めない人いますよね。夏場、こっちがストール羽織って冷房寒いアピールしてるのに、限界まで温度下げようとする男子」"
    hide head
    voice "audio/voice/00/CMM/01/HA/ha016.ogg"
    hachiman "「それな。や、俺も小町とめっちゃ言い争いになる」"
    show head iroha school_uniform
    voice "audio/voice/00/CMM/01/IR/ir005.ogg"
    iroha "「小町？ 誰ですか？ お米？」"
    hide head
    voice "audio/voice/00/CMM/01/HA/ha017.ogg"
    hachiman "「お米じゃねぇよ」"
    show head yui school_uniform
    voice "audio/voice/00/CMM/01/YUI/yui008.ogg"
    yui "「あ、小町ちゃんはね、ヒッキーの妹」"

    scene ev clubroom_tea a with dissolve
    show head yukino school_uniform
    voice "audio/voice/00/CMM/01/YUK/yuk005.ogg"
    yukino "「順調にいけば、来年には私たちの後輩になるわね」"
    show head iroha school_uniform
    voice "audio/voice/00/CMM/01/IR/ir006.ogg"
    iroha "「はぁ、そうですか。先輩の妹かぁ〜。……大変そうですね」"
    hide head
    voice "audio/voice/00/CMM/01/HA/ha018.ogg"
    hachiman "「そうなんだよ、ちょうど受験生だし、難しい年ごろだし……」"
    show head iroha school_uniform
    voice "audio/voice/00/CMM/01/IR/ir007.ogg"
    iroha "「いえ、先輩と暮らすとかちょっと大変そうだなと……」"
    hide head
    voice "audio/voice/00/CMM/01/HA/ha019.ogg"
    hachiman "「おっと、予想外の角度から放り込んできたねぇ……。こいつ、いいスライダーもってんなぁ……」"
    show head yukino school_uniform
    voice "audio/voice/00/CMM/01/YUK/yuk006.ogg"
    yukino "「そうね……。確かに、一緒に暮らすとなると……」"
    show head yui school_uniform
    voice "audio/voice/00/CMM/01/YUI/yui009.ogg"
    yui "「あー、うん……」"
    show head iroha school_uniform
    voice "audio/voice/00/CMM/01/IR/ir008.ogg"
    iroha "「ですよね！ こんなだいぶアレでかなりアレな、ついでに空気読めない人……」"
    hide head
    voice "audio/voice/00/CMM/01/HA/ha020.ogg"
    hachiman "「待て待て。違うぞ、俺はちゃんと空気読んでる。さっきもそうだ」"

    scene ev clubroom_tea b with dissolve
    show head iroha school_uniform
    voice "audio/voice/00/CMM/01/IR/ir009.ogg"
    iroha "「え〜？ ほんとにござるか〜？」"
    hide head
    voice "audio/voice/00/CMM/01/HA/ha021.ogg"
    hachiman "「え、だってそのカフェ、すごくお洒落なんでしょ？ 俺はいかないほうが良くない？ 雰囲気って大事じゃない？」"
    show head iroha school_uniform
    voice "audio/voice/00/CMM/01/IR/ir010.ogg"
    iroha "「あ、すごい。ちゃんと空気読めてるじゃないですか」"
    hide head
    voice "audio/voice/00/CMM/01/HA/ha022.ogg"
    hachiman "「だろ？」"
    show head yui school_uniform
    voice "audio/voice/00/CMM/01/YUI/yui010.ogg"
    yui "「得意げなのおかしいから！ 別にヒッキーがいても店の雰囲気おかしくならないし……」"

    scene ev clubroom_tea a with dissolve
    show head yukino school_uniform
    voice "audio/voice/00/CMM/01/YUK/yuk007.ogg"
    yukino "「そうよ。誰もあなたのことなんて気にしないわ」"
    hide head
    voice "audio/voice/00/CMM/01/HA/ha023.ogg"
    hachiman "「言い方棘あるぅ〜……。けどまぁそうか。気にしないか」"
    show head yukino school_uniform
    voice "audio/voice/00/CMM/01/YUK/yuk008.ogg"
    yukino "「ええ。きっとあなたをそっとしておいてくれるし、『いらっしゃいませ』だって言われないし、注文も聞きに来ないわ」"
    hide head
    voice "audio/voice/00/CMM/01/HA/ha024.ogg"
    hachiman "「それはもう店側から拒否られちゃってんだよなぁ……」"
    voice "audio/voice/00/CMM/01/HA/ha025.ogg"
    hachiman "「いやまぁ別にいいけど。俺みたいなのは家のコタツで出涸らしの緑茶でも啜ってるほうが性に合う。ていうか、オサレ喫茶よりそっちのほうが断然いい」"
    show head yui school_uniform
    voice "audio/voice/00/CMM/01/YUI/yui011.ogg"
    yui "「あはは……でも気持ちはわからなくないかも……。コタツって一度入ったら、なかなか抜け出せないよね。ぬくぬくで」"
    show head iroha school_uniform
    voice "audio/voice/00/CMM/01/IR/ir011.ogg"
    iroha "「確かに。ゴロゴロしながらスマホいじるのもいいですしね〜」"
    hide head
    voice "audio/voice/00/CMM/01/HA/ha026.ogg"
    hachiman "「だろ？ コタツは最強だ。冬場に限って言えば、コタツ喫茶を出店すればオサレ喫茶を駆逐できるぞ」"
    show head yukino school_uniform
    voice "audio/voice/00/CMM/01/YUK/yuk009.ogg"
    yukino "「また馬鹿げたことを……」"
    hide head
    voice "audio/voice/00/CMM/01/HA/ha027.ogg"
    hachiman "「あながち馬鹿にもできないと思うがな。コタツ最強説の根拠は他にもあるし」"
    show head yui school_uniform
    voice "audio/voice/00/CMM/01/YUI/yui012.ogg"
    yui "「たとえば？」"
    hide head
    voice "audio/voice/00/CMM/01/HA/ha028.ogg"
    hachiman "「コタツには猫も寄ってくる」"
    show head yukino school_uniform
    voice "audio/voice/00/CMM/01/YUK/yuk010.ogg"
    yukino "「最強だわ」"
    show head yui school_uniform
    voice "audio/voice/00/CMM/01/YUI/yui013.ogg"
    yui "「あっさり説得された！？」"
    show head yukino school_uniform
    voice "audio/voice/00/CMM/01/YUK/yuk011.ogg"
    yukino "「コタツの中の猫を足裏でこねるもよし、膝の上で愛でるもよし……ふふ」"
    hide head
    hachiman "（雪ノ下は猫大好きフリスキーだからなぁ）"
    show head iroha school_uniform
    voice "audio/voice/00/CMM/01/IR/ir012.ogg"
    iroha "「コタツもいいですけどー、お洒落な店も押さえておかないと、いざって時に困りますよ？」"
    show head yui school_uniform
    voice "audio/voice/00/CMM/01/YUI/yui014.ogg"
    yui "「確かに！ 困るよー？」"

    scene ev clubroom_tea b with dissolve
    hide head
    voice "audio/voice/00/CMM/01/HA/ha030.ogg"
    hachiman "「別に困らねぇだろ。災害時に押さえとくべきなのは避難場所と連絡手段と——」"
    show head yui school_uniform
    voice "audio/voice/00/CMM/01/YUI/yui015.ogg"
    yui "「いや、今言ってる《いざって時》ってそうじゃないし……」"
    show head iroha school_uniform
    voice "audio/voice/00/CMM/01/IR/ir013.ogg"
    iroha "「ハァ……。でた、クソみたいなすっとぼけ。先輩ってほんとアレですよね。なんていうか、甲斐性なし？」"
    hide head
    voice "audio/voice/00/CMM/01/HA/ha031.ogg"
    hachiman "「甲斐性なしか。満更でもないな。俺、養われたい側の人間だし。むしろ褒め言葉まである」"

    scene ev clubroom_tea a with dissolve
    show head yukino school_uniform
    voice "audio/voice/00/CMM/01/YUK/yuk012.ogg"
    yukino "「だそうよ、一色さん？ もっとクズだのゴミだのヒキガヤクンだの褒めてあげて」"
    hide head
    voice "audio/voice/00/CMM/01/HA/ha032.ogg"
    hachiman "「人の名前を悪口扱いしないでくれる？」"

    scene bg clubroom day with dissolve
    show head iroha school_uniform
    voice "audio/voice/00/CMM/01/IR/ir014.ogg"
    iroha "「まぁ、先輩ですしね……」"
    hide head
    hachiman "（先輩DEATH死ね！ に聞こえる……。二回死んじゃうよぉ〜）"
    show head iroha school_uniform
    voice "audio/voice/00/CMM/01/IR/ir015.ogg"
    iroha "「この前のマラソン大会でも、ほぼビリでしたし、なんかボロボロで汚かったですし……」"
    hide head
    voice "audio/voice/00/CMM/01/HA/ha034.ogg"
    hachiman "「いやそれは葉山の件があってだな……」"
    show head iroha school_uniform
    voice "audio/voice/00/CMM/01/IR/ir016.ogg"
    iroha "「わたし、応援してたんですよ？」"
    hide head
    voice "audio/voice/00/CMM/01/HA/ha035.ogg"
    hachiman "「そうね、葉山のついでにね……」"
    show head iroha school_uniform
    voice "audio/voice/00/CMM/01/IR/ir017.ogg"
    iroha "「まぁ、そうですけど……。でも、ちゃんと応援はしてました。だから、……もうちょっと格好つけようとしてほしかったです」"
    hide head
    voice "audio/voice/00/CMM/01/HA/ha036.ogg"
    hachiman "「お、おう……なんか、ごめんね……？」"

    scene ev clubroom_tea b with dissolve
    show head yui school_uniform
    voice "audio/voice/00/CMM/01/YUI/yui016.ogg"
    yui "「結構、かっこよかったと思うけどな……」"
    hide head
    voice "audio/voice/00/CMM/01/HA/ha037.ogg"
    hachiman "「え」"
    show head yui school_uniform
    voice "audio/voice/00/CMM/01/YUI/yui017.ogg"
    yui "「あ！ あれは、あれでね！ その、頑張ってる感がね！ ボロボロで汚くて……ヒッキーらしいっていうか！」"
    hide head
    voice "audio/voice/00/CMM/01/HA/ha038.ogg"
    hachiman "「俺らしさとは……」"

    scene ev clubroom_tea a with dissolve
    show head yukino school_uniform
    voice "audio/voice/00/CMM/01/YUK/yuk013.ogg"
    yukino "「あれだけボロボロだと、あなた自身の澱んだ目やそこはかとないみすぼらしさも目立たなくなるものね」"
    hide head
    voice "audio/voice/00/CMM/01/HA/ha039.ogg"
    hachiman "「ふたりしてフォローになってないんだよなぁ……」"
    show head yukino school_uniform
    voice "audio/voice/00/CMM/01/YUK/yuk014.ogg"
    yukino "「……けれど、どんなに泥臭くても、汚くても、最後には何とかしてしまうんだから、……一応、格好はついているのよね」"
    hide head
    voice "audio/voice/00/CMM/01/HA/ha040.ogg"
    hachiman "「お、おう……」"
    show head yukino school_uniform
    voice "audio/voice/00/CMM/01/YUK/yuk015.ogg"
    yukino "「だから、その……、とりあえず、ご苦労さま」"
    hide head
    voice "audio/voice/00/CMM/01/HA/ha041.ogg"
    hachiman "「……どうも」"
    show head iroha school_uniform
    voice "audio/voice/00/CMM/01/IR/ir018.ogg"
    iroha "「……え、なんですかこの流れ。これだと、わたしがつまんないイチャモンつけたみたいになってません？」"
    show head yukino school_uniform
    voice "audio/voice/00/CMM/01/YUK/yuk016.ogg"
    yukino "「あら、そんなことないでしょう。比企谷くんはボロボロで汚い……とてもいい指摘だったわ」"
    hide head
    voice "audio/voice/00/CMM/01/HA/ha042.ogg"
    hachiman "「全然よくねぇよ……。まぁでも、ついでとはいえ、あの時応援してくれたのは素直にありがたかったわ」"

    scene bg clubroom day with dissolve
    show head iroha school_uniform
    voice "audio/voice/00/CMM/01/IR/ir019.ogg"
    iroha "「へ？」"
    hide head
    voice "audio/voice/00/CMM/01/HA/ha043.ogg"
    hachiman "「次また応援されるようなことがあったら、格好つけられるように善処する」"
    show head iroha school_uniform
    voice "audio/voice/00/CMM/01/IR/ir020.ogg"
    iroha "「……な、ならいいんです！ まぁ、先輩が善処するっていう時はだいたいしないと思いますけど！」"
    hide head
    voice "audio/voice/00/CMM/01/HA/ha044.ogg"
    hachiman "「よくわかってるな」"
    show head iroha school_uniform
    voice "audio/voice/00/CMM/01/IR/ir021.ogg"
    iroha "「けど、それでいいかもですね。先輩、下手に格好つけると、気持ち悪くなりますもんね」"
    hide head
    voice "audio/voice/00/CMM/01/HA/ha045.ogg"
    hachiman "「よくわかってるな……」"
    show head iroha school_uniform
    voice "audio/voice/00/CMM/01/IR/ir022.ogg"
    iroha "「次からは期待しないで応援することにします」"
    hide head
    voice "audio/voice/00/CMM/01/HA/ha046.ogg"
    hachiman "「あぁ、そうしてくれ」"
    voice "audio/voice/00/CMM/01/HA/ha047.ogg"
    hachiman "「そういや一色さぁ……、君、なんでいるの？」"
    show head iroha school_uniform
    voice "audio/voice/00/CMM/01/IR/ir023.ogg"
    iroha "「え、今更ですか？」"
    hide head
    voice "audio/voice/00/CMM/01/HA/ha048.ogg"
    hachiman "「まぁ、生徒会が暇すぎてこっちに来たんだろうけど」"
    show head iroha school_uniform
    voice "audio/voice/00/CMM/01/IR/ir024.ogg"
    iroha "「それもありますけど……それだけじゃなくてですね。実はみなさんにお話が……」"
    show head yukino school_uniform
    voice "audio/voice/00/CMM/01/YUK/yuk017.ogg"
    yukino "「また依頼かしら？」"
    show head iroha school_uniform
    voice "audio/voice/00/CMM/01/IR/ir025.ogg"
    iroha "「いえ、依頼っていうわけじゃ……」"
    show head yui school_uniform
    voice "audio/voice/00/CMM/01/YUI/yui018.ogg"
    yui "「あ、女子だけのほうが話しやすいことだったりする？ ちょっとヒッキーにいなくなってもらう？」"
    hide head
    voice "audio/voice/00/CMM/01/HA/ha049.ogg"
    hachiman "「言い方。言い方が怖ぇよ……」"
    show head iroha school_uniform
    voice "audio/voice/00/CMM/01/IR/ir026.ogg"
    iroha "「あ、いえ、先輩にも聞いてもらわなくちゃいけないことです。……ただちょっと……」"
    hide head
    voice "audio/voice/00/CMM/01/HA/ha050.ogg"
    hachiman "「……一色」"
    voice "audio/voice/00/CMM/01/HA/ha051.ogg"
    hachiman "「面倒事は嫌だが、ほんっとうに嫌だが。……もったいぶらずに言ってくれ。ちゃんと聞くから」"
    show head iroha school_uniform
    voice "audio/voice/00/CMM/01/IR/ir027.ogg"
    iroha "「……はい、わかりました。じゃあ言いますね」"
    voice "audio/voice/00/CMM/01/IR/ir028.ogg"
    iroha "「奉仕部、なくなるそうです」"
    hide head
    voice "audio/voice/00/CMM/01/HA/ha052.ogg"
    hachiman "「…………は？」"
    show head yukino school_uniform
    voice "audio/voice/00/CMM/01/YUK/yuk018.ogg"
    yukino "「え……？」"
    show head yui school_uniform
    voice "audio/voice/00/CMM/01/YUI/yui019.ogg"
    yui "「ええええええええっ！？」"
    return
