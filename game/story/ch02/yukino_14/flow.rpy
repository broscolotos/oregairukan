label ch02_yukino_14:
    window auto hide
    play ambient "audio/sfx/steps/se00_17l_running_long_2_loop.ogg" loop
    scene black
    with dissolve
    "息が上がる。汗が流れる。心臓が跳ねる。足が震える。手は冷たくなる。"

    "それでも、——止まるな、止まるな。と自分に言い聞かせて、俺は足を送り出す。"

    "そのたび、鞄の中に突っ込んだ小さな箱がかたかた震える。"

    "吐き出す白い息は、街灯に照らされ、淡いオレンジに染まっていた。"

    "あれから2時間弱経っている……。"

    "なんとか引き留めてもらえるよう一色に頼みはしたが、うまくいったかはわからない。"

    hachiman "（思ったより、時間がかかったな……。まだ残っててくれればいいんだが……）"

    stop ambient
    play music "audio/bgm/bgm63_the_distance_quietly_grows_loop.ogg"
    scene bg sky evening
    with Fade(0.4, 0.2, 0.4)
    "すでに、会場に彼女の姿はなかった。"

    "ワークショップのテントにも、ステージ裏にも、控室にもいない。"

    hachiman "（どこにいるんだ、あいつ……）"

    hachiman "（あいつの性格的に、自分の仕事が終わったからさっさと帰るってことはないよな……。たぶん、最後まで見届けるつもりで、会場を見られる場所にいる……。となると……）"

    "思い浮かぶ場所は、1箇所ぐらいしかない。"

    "<2493>にもすがる思いで、会場横のショッピングモールへと向かった。"

    window auto hide
    stop music fadeout 0.4
    play sound "audio/sfx/steps/se00_01_running_away_2.ogg"
    scene black
    with ImageDissolve(im.Scale("images/mask/streaks_horizontal.webp", 1920, 1080), 0.4, 8, reverse=True)
    pause 0.5
    play sound "audio/sfx/steps/se00_29_step_2.ogg"
    scene bg lobby evening
    with ImageDissolve(im.Scale("images/mask/streaks_horizontal.webp", 1920, 1080), 0.4, 8, reverse=True)
    hachiman "（……いたっ！）"

    voice "audio/voice/02/YUK/14/HA/ha000.ogg"
    hachiman "「雪ノ下……！」"

    show yukino school_uniform far_right surprised at kan_ch01_stand(960) zorder 3
    with dissolve
    show head yukino school_uniform face_right surprised
    voice "audio/voice/02/YUK/14/YUK/yuk000.ogg"
    yukino "「っ！？」"

    play music "audio/bgm/bgm66_all_i_can_do_is_wish_loop.ogg"
    voice "audio/voice/02/YUK/14/YUK/yuk001.ogg"
    yukino "「比企谷……くん？」"

    show yukino school_uniform mid_right surprised
    with dissolve
    hide head
    voice "audio/voice/02/YUK/14/HA/ha001.ogg"
    hachiman "「……よぉ」"

    show head yukino school_uniform face_right surprised
    voice "audio/voice/02/YUK/14/YUK/yuk002.ogg"
    yukino "「どうして……由比ヶ浜さんは？ 一緒じゃないの……？」"

    hide head
    voice "audio/voice/02/YUK/14/HA/ha002.ogg"
    hachiman "「……ちょっと前は一緒にいた」"

    show yukino school_uniform mid_right stare
    with dissolve
    show head yukino school_uniform face_right stare
    voice "audio/voice/02/YUK/14/YUK/yuk003.ogg"
    yukino "「だったら、なぜこんなところに？ 彼女から、チョコ、……もらったんでしょう？」"

    hide head
    voice "audio/voice/02/YUK/14/HA/ha003.ogg"
    hachiman "「……ああ」"

    voice "audio/voice/02/YUK/14/HA/ha004.ogg"
    hachiman "「ちゃんともらったぞ。本気の本気の本気の、友チョコってやつを」"

    show yukino school_uniform mid_right frown
    with dissolve
    show head yukino school_uniform face_right frown
    voice "audio/voice/02/YUK/14/YUK/yuk004.ogg"
    yukino "「え……？ 友、チョコ？」"

    hide head
    voice "audio/voice/02/YUK/14/HA/ha005.ogg"
    hachiman "「そうだ」"

    show head yukino school_uniform face_right frown
    voice "audio/voice/02/YUK/14/YUK/yuk005.ogg"
    yukino "「そんな……どうして……」"

    hide head
    voice "audio/voice/02/YUK/14/HA/ha006.ogg"
    hachiman "「どうしてもなにも……。あいつがそう言ったんだから、そうなんだろ」"

    show yukino school_uniform mid_right annoyed
    with dissolve
    show head yukino school_uniform face_right annoyed
    voice "audio/voice/02/YUK/14/YUK/yuk006.ogg"
    yukino "「……あなたは、それでよかったの？」"

    hide head
    voice "audio/voice/02/YUK/14/HA/ha007.ogg"
    hachiman "「ああ、文句なんてあるはずねぇ。むしろジーンと来たわ。あんな面と向かって友達って呼んでもらえたのは、生まれて初めての経験だ」"

    voice "audio/voice/02/YUK/14/HA/ha008.ogg"
    hachiman "「これは皮肉とか自虐じゃないぞ。心の底からそう思ってる」"

    show yukino school_uniform mid_right stare
    with dissolve
    show head yukino school_uniform face_right stare
    voice "audio/voice/02/YUK/14/YUK/yuk007.ogg"
    yukino "「……そう。それは良かったわね」"

    hide head
    voice "audio/voice/02/YUK/14/HA/ha009.ogg"
    hachiman "「あぁ、俺にとって、あいつは《友達》なんだ」"

    show head yukino school_uniform face_right stare
    voice "audio/voice/02/YUK/14/YUK/yuk008.ogg"
    yukino "「…………」"

    hide head
    voice "audio/voice/02/YUK/14/HA/ha010.ogg"
    hachiman "「でも……お前は違う」"

    show yukino school_uniform mid_right surprised
    with dissolve
    show head yukino school_uniform face_right surprised
    voice "audio/voice/02/YUK/14/YUK/yuk009.ogg"
    yukino "「……っ！」"

    hide head
    voice "audio/voice/02/YUK/14/HA/ha011.ogg"
    hachiman "「お前とは友達とか、そういう関係じゃない……もっと違う関係でありたい」"

    voice "audio/voice/02/YUK/14/HA/ha012.ogg"
    hachiman "「それを伝えたくて、お前を探して、ここに来た」"

    show yukino school_uniform mid_right annoyed
    with dissolve
    show head yukino school_uniform face_right annoyed
    voice "audio/voice/02/YUK/14/YUK/yuk010.ogg"
    yukino "「……そんなの、無理よ」"

    voice "audio/voice/02/YUK/14/YUK/yuk011.ogg"
    yukino "「前にも話したでしょう。私は、……あなたがいなくても大丈夫なように、ちゃんとできるようにって……。そうすれば、ずっとこのまま私たちの関係を続けられると思って……」"

    hide head
    voice "audio/voice/02/YUK/14/HA/ha013.ogg"
    hachiman "「お前が言わんとしてることはわからなくもない」"

    voice "audio/voice/02/YUK/14/HA/ha014.ogg"
    hachiman "「けど結局、腑に落ちなかった」"

    voice "audio/voice/02/YUK/14/HA/ha015.ogg"
    hachiman "「やっぱ俺たちの関係は、依存とかそういう言葉で、簡単に片付けられるもんじゃねぇはずなんだ」"

    show head yukino school_uniform face_right annoyed
    voice "audio/voice/02/YUK/14/YUK/yuk012.ogg"
    yukino "「…………」"

    hide head
    voice "audio/voice/02/YUK/14/HA/ha016.ogg"
    hachiman "「だから、言葉なんかじゃ伝えたくない」"

    play sound "audio/sfx/interactions/se01_64_plastic_bag_rustle.ogg"
    "がさっと、鞄の中で袋が音を立てる。"

    play sound "audio/sfx/interactions/se01_10_paper_bag_rustle.ogg"
    "俺は鞄に手を突っ込み、はやる気持ちを抑えながら、小さな袋を取り出した。"

    stop sound
    "袋の中には、小さな箱。"

    "ビロード張りの蓋にそっと触れ、ゆっくり、慎重に開く。瞬間、きらと光が漏れる。"

    show yukino school_uniform mid_right frown
    with dissolve
    show head yukino school_uniform face_right frown
    voice "audio/voice/02/YUK/14/YUK/yuk013.ogg"
    yukino "「それ……ペアリング？」"

    hide head
    "驚きとも戸惑いともつかない雪ノ下の声音。その言葉の通り、箱の中にはペアリングが収まっている。"

    "ディスティニーランドで、彼女がショーウインドウ越しに見つめていたあのペアリングだ。"

    "けれど、雪ノ下の視線はあの時と違い、憂いに満ちていた。"

    show yukino school_uniform mid_right annoyed
    with dissolve
    show head yukino school_uniform face_right annoyed
    voice "audio/voice/02/YUK/14/YUK/yuk014.ogg"
    yukino "「そんなの、受け取れない……」"

    hide head
    "俯き、瞳に涙をためて、小さく頭を振る彼女を見て、俺は我知らず微苦笑を漏らしていた。"

    voice "audio/voice/02/YUK/14/HA/ha017.ogg"
    hachiman "「だろうな。俺もそう思う」"

    show head yukino school_uniform face_right annoyed
    voice "audio/voice/02/YUK/14/YUK/yuk015.ogg"
    yukino "「え……？」"

    hide head
    voice "audio/voice/02/YUK/14/HA/ha018.ogg"
    hachiman "「簡単に受け取られちゃ困る。これじゃあまだ足りねぇんだ」"

    voice "audio/voice/02/YUK/14/HA/ha019.ogg"
    hachiman "「言葉だけじゃなく、目に見える形とか、確かなものとか、馬鹿みてぇな行動とか足しても……そういうの全部込みでも、まだ全然伝えきれねぇんだよ」"

    voice "audio/voice/02/YUK/14/HA/ha020.ogg"
    hachiman "「こんなこと言うのも、こんなことすんのも、死ぬほど恥ずかしくて今すぐ死にたい気分なんだけど……」"

    voice "audio/voice/02/YUK/14/HA/ha021.ogg"
    hachiman "「お前は望んでないかもしれないけど……、俺は関わり続けたいと思ってる。義務とか約束とかじゃない、意志の問題だ」"

    voice "audio/voice/02/YUK/14/HA/ha022.ogg"
    hachiman "「お前の人生歪める権利を俺にくれ」"

    show head yukino school_uniform face_right annoyed
    voice "audio/voice/02/YUK/14/YUK/yuk016.ogg"
    yukino "「……歪めるって何？ どういう意味で言ってるの」"

    hide head
    voice "audio/voice/02/YUK/14/HA/ha023.ogg"
    hachiman "「たぶん、俺もお前も普通に進学して、いやいやでも就職して、それなりに真っ当に生きると思う。けど、関わり合うと、なんか遠回りしたり足踏みしたり、いろいろするだろ」"

    voice "audio/voice/02/YUK/14/HA/ha024.ogg"
    hachiman "「……だから、人生がちょっと歪む」"

    show yukino school_uniform mid_right pout
    with dissolve
    show head yukino school_uniform face_right pout
    voice "audio/voice/02/YUK/14/YUK/yuk017.ogg"
    yukino "「そういうことなら、もうずいぶん歪んだわ」"

    hide head
    voice "audio/voice/02/YUK/14/HA/ha025.ogg"
    hachiman "「俺もそう思う。出会って、話して、知って、そのたびに、歪んだ気がする」"

    show head yukino school_uniform face_right pout
    voice "audio/voice/02/YUK/14/YUK/yuk018.ogg"
    yukino "「あなたが歪んでいるのは元々でしょう。私もだけれど」"

    hide head
    voice "audio/voice/02/YUK/14/HA/ha026.ogg"
    hachiman "「これからはもっと歪む。けど、人の人生歪める以上、対価は払うつもりだ」"

    voice "audio/voice/02/YUK/14/HA/ha027.ogg"
    hachiman "「俺がお前に渡せるものは、時間とか感情とか将来とか人生とか、そういう曖昧なものしかないけど」"

    voice "audio/voice/02/YUK/14/HA/ha028.ogg"
    hachiman "「元から大した人生送ってねぇし。それだけじゃ全然足りねぇかもしんねぇけど……。それでもだ、雪ノ下」"

    show head yukino school_uniform face_right pout
    voice "audio/voice/02/YUK/14/YUK/yuk019.ogg"
    yukino "「…………」"

    hide head
    voice "audio/voice/02/YUK/14/HA/ha029.ogg"
    hachiman "「諸々全部やるから、お前の人生に関わらせてくれ」"

    show yukino school_uniform mid_right frown
    with dissolve
    show head yukino school_uniform face_right frown
    voice "audio/voice/02/YUK/14/YUK/yuk020.ogg"
    yukino "「そんなの釣り合い取れてない……私の人生に、そんな価値なんてないもの……」"

    hide head
    voice "audio/voice/02/YUK/14/HA/ha030.ogg"
    hachiman "「なら、安心だな。俺の人生も今んとこあんまり価値がついてなくてな。不人気銘柄でほとんど底値だ」"

    voice "audio/voice/02/YUK/14/HA/ha031.ogg"
    hachiman "「だから、契約するなら今が1番おすすめだぞ。今ならもれなく指輪がついてくるし」"

    show yukino school_uniform mid_right annoyed
    with dissolve
    show head yukino school_uniform face_right annoyed
    voice "audio/voice/02/YUK/14/YUK/yuk021.ogg"
    yukino "「…………ばか」"

    voice "audio/voice/02/YUK/14/YUK/yuk022.ogg"
    yukino "「本当、なんでそんなくだらない言葉ばっかり……。もっと他に言うことあるでしょ」"

    hide head
    voice "audio/voice/02/YUK/14/HA/ha032.ogg"
    hachiman "「言えねぇだろ。こんなの、言葉になってたまるかよ……」"

    voice "audio/voice/02/YUK/14/HA/ha033.ogg"
    hachiman "「まぁ、そういうの諸々含めて全部やる。よければ受け取ってくれ」"

    show yukino school_uniform near_right annoyed
    with dissolve
    "そっと捧げるように、俺はリングの入った箱を差し出す。"

    "雪ノ下が見つめる先、ふたつ並んだ銀の環が街灯の光に照らされていた。"

    "雪ノ下はほんの一瞬、手を伸ばしかけ、やがてゆっくり力なくその手を下ろした。"

    show yukino school_uniform near_left annoyed
    with dissolve
    show head yukino school_uniform face_left annoyed
    voice "audio/voice/02/YUK/14/YUK/yuk023.ogg"
    yukino "「……受け取れない」"

    hide head
    voice "audio/voice/02/YUK/14/HA/ha034.ogg"
    hachiman "「そうか……。わかった」"

    "自己満足と言われてしまえばそうかもしれない。けれど、俺は確かに満足していた。"

    "ここまでできたのなら、俺にしては上出来。"

    "この想いごと、箱の蓋を閉じようとした。"

    stop music fadeout 0.4
    show head yukino school_uniform face_left annoyed
    voice "audio/voice/02/YUK/14/YUK/yuk024.ogg"
    yukino "「——だから」"

    hide head
    "言って、雪ノ下は俺の袖をつかむ。くいっと微かな力で俺の手を引き……"

    "そして、そっと、左手を伸ばした。"

    play music "audio/bgm/bgm68_and_so_they_decide_loop.ogg"
    scene ev yukino_flowers a
    with dissolve
    voice "audio/voice/02/YUK/14/YUK/yuk025.ogg"
    yukino "「……あなたが嵌めて」"

    "言葉は少なく、視線もそらしているものの、朱に色づいた頬と震えた指先が、彼女の返事を雄弁に語っている。"

    voice "audio/voice/02/YUK/14/HA/ha035.ogg"
    hachiman "「……」"

    "俺は彼女の指先にそっと触れる。"

    scene ev yukino_flowers b
    with dissolve
    "なるべくゆっくり、優しく、祈るように、誓うように。"

    scene ev yukino_flowers c
    with dissolve
    "薬指に、サイズの合わない環を通した。"

    scene ev yukino_flowers d
    with dissolve
    voice "audio/voice/02/YUK/14/HA/ha036.ogg"
    hachiman "「……じゃあ、とりあえず契約成立ってことで。あ、クーリングオフとか特にないけどいい？」"

    play sound "audio/sfx/interactions/se01_82_bowling_pin_hit.ogg"
    window auto hide
    scene white
    with burst_open
    pause 0.4
    scene ev yukino_flowers d
    with Dissolve(0.8)
    voice "audio/voice/02/YUK/14/YUK/yuk026.ogg"
    yukino "「ばか」"

    voice "audio/voice/02/YUK/14/HA/ha037.ogg"
    hachiman "「あいったぁ……。いや、指輪した手で殴るのはダメだろ」"

    voice "audio/voice/02/YUK/14/YUK/yuk027.ogg"
    yukino "「……私、たぶんとても面倒な人間だと思うわ」"

    voice "audio/voice/02/YUK/14/HA/ha038.ogg"
    hachiman "「知ってる」"

    voice "audio/voice/02/YUK/14/YUK/yuk028.ogg"
    yukino "「とにかくずっと迷惑をかけてばかり」"

    voice "audio/voice/02/YUK/14/HA/ha039.ogg"
    hachiman "「今更だろ」"

    voice "audio/voice/02/YUK/14/YUK/yuk029.ogg"
    yukino "「頑固で、可愛げもない」"

    voice "audio/voice/02/YUK/14/HA/ha040.ogg"
    hachiman "「まぁ、そうだな」"

    voice "audio/voice/02/YUK/14/YUK/yuk030.ogg"
    yukino "「……そこは否定してほしかったけれど」"

    voice "audio/voice/02/YUK/14/HA/ha041.ogg"
    hachiman "「無茶言うなよ」"

    voice "audio/voice/02/YUK/14/YUK/yuk031.ogg"
    yukino "「あなたに頼りきりで、どんどんダメになる気がする」"

    voice "audio/voice/02/YUK/14/HA/ha042.ogg"
    hachiman "「俺がもっとダメになればいいだけだな。みんなダメになればダメなヤツはいなくなる」"

    voice "audio/voice/02/YUK/14/YUK/yuk032.ogg"
    yukino "「……それから」"

    voice "audio/voice/02/YUK/14/HA/ha043.ogg"
    hachiman "「いいよ」"

    voice "audio/voice/02/YUK/14/HA/ha044.ogg"
    hachiman "「どんなに面倒くさくてもいい。厄介でもいい。逆にそこがいいまである」"

    scene ev yukino_flowers e
    with dissolve
    voice "audio/voice/02/YUK/14/YUK/yuk033.ogg"
    yukino "「……なにそれ、全然嬉しくない」"

    voice "audio/voice/02/YUK/14/HA/ha045.ogg"
    hachiman "「拗らせすぎてて時々本気で意味わかんねぇし、腹立つ時も普通にあるけど、そういうの全部しょうがねぇなって思えるし、俺も似たようなもんだからな」"

    voice "audio/voice/02/YUK/14/HA/ha046.ogg"
    hachiman "「……たぶん文句言いながらも大概のことには付き合っていける」"

    scene ev yukino_flowers f
    with dissolve
    voice "audio/voice/02/YUK/14/YUK/yuk034.ogg"
    yukino "「……そう……」"

    voice "audio/voice/02/YUK/14/YUK/yuk035.ogg"
    yukino "「じゃあ……これ……」"

    scene bg lobby evening
    show yukino school_uniform near_right blush at kan_ch01_stand(960) zorder 3
    with dissolve
    "たどたどしく言いながら、雪ノ下は懐から包みを取り出した。"

    show head yukino school_uniform face_right blush
    voice "audio/voice/02/YUK/14/YUK/yuk036.ogg"
    yukino "「受け取って、ください……」"

    hide head
    voice "audio/voice/02/YUK/14/HA/ha047.ogg"
    hachiman "「なんで急に敬語……？」"

    show head yukino school_uniform face_right blush
    voice "audio/voice/02/YUK/14/YUK/yuk037.ogg"
    yukino "「いいから……ん」"

    hide head
    "言われるがままに包みを受け取ると、それはまだ微かに温かく、ほのかな甘い香りを漂わせていた。"

    show head yukino school_uniform face_right blush
    voice "audio/voice/02/YUK/14/YUK/yuk038.ogg"
    yukino "「あなたにあげるつもりはなかったから、ラッピングとかは雑だけれど……。でも、ちゃんとあなたを想って作ったチョコではあるから……」"

    hide head
    voice "audio/voice/02/YUK/14/HA/ha048.ogg"
    hachiman "「……友チョコ？」"

    "持ち前の疑り深さと卑屈さが出て、ついアホなことを聞いてしまう。"

    show yukino school_uniform near_right vhappy
    with dissolve
    "それでも雪ノ下は健気な面持ちで、ふるふると首を振った。"

    show head yukino school_uniform face_right vhappy
    voice "audio/voice/02/YUK/14/YUK/yuk039.ogg"
    yukino "「……本命です」"

    hide head
    "それは、俺からの遠回しな告白に対する、まっすぐな答えだった。"

    "これまで1歩、1歩と進んでは離れてを繰り返して、最後に踏み込んで……。"

    "俺は……俺たちは、やっと自分たちの想いの一部を、伝え合うことができたのだ。"

    stop music fadeout 2.0
    scene black
    with Dissolve(1.0)
    pause 2.0
    return
