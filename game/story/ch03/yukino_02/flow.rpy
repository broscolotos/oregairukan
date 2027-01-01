label ch03_yukino_02:
    window auto hide
    play music "audio/bgm/bgm10_see_you_tomorrow_at_dusk_loop.ogg"
    scene bg school_hallway evening
    with dissolve
    "部室での時間はあっという間に過ぎ、下校時間を迎えた。"

    "雪ノ下が部室の鍵を返却しに行き、他の部員たちは先に帰った。"

    "昇降口で雪ノ下を待つのは、俺ひとり。ここ最近はいつもそうだ。"

    "鍵の返却は本来、部長である小町の役目ではあるし、さほど時間がかかるものでもない。"

    "それでも雪ノ下を待つことなく、他の部員たちが先に帰っていくのは……、"

    hachiman "（俺たちに気を遣ってくれてんだろうなぁ）"

    play sound "audio/sfx/steps/se00_06_walking_toward_1_ringing.ogg"
    show yukino school_uniform mid_left pout at kan_ch01_stand(960) zorder 3
    with dissolve
    show head yukino school_uniform face_left pout
    voice "audio/voice/03/YUK/02/YUK/yuk000.ogg"
    yukino "「お待たせ」"

    hide head
    voice "audio/voice/03/YUK/02/HA/ha000.ogg"
    hachiman "「おう」"

    "からかい上手で気遣い上手な部員たちのおかげで、下校は俺と雪ノ下のふたりきり。"

    stop music fadeout 0.5
    scene black
    with Dissolve(0.5)
    pause 1.4
    play music "audio/bgm/bgm32_things_already_in_motion_loop.ogg"
    scene bg school_road evening
    show yukino school_uniform near_right pout at kan_ch01_stand(960) zorder 3
    with Dissolve(0.5)
    show head yukino school_uniform face_right pout
    voice "audio/voice/03/YUK/02/YUK/yuk001.ogg"
    yukino "「そういえばボウリングのことだけれど、どうするの？」"

    hide head
    voice "audio/voice/03/YUK/02/HA/ha001.ogg"
    hachiman "「あー、それなぁ……雑にイジられるのキツいが……」"

    show head yukino school_uniform face_right pout
    voice "audio/voice/03/YUK/02/YUK/yuk002.ogg"
    yukino "「…………」"

    hide head
    voice "audio/voice/03/YUK/02/HA/ha002.ogg"
    hachiman "「まぁ、前向きに検討しようとは思う。本当に」"

    show yukino school_uniform near_right vhappy
    with dissolve
    show head yukino school_uniform face_right vhappy
    voice "audio/voice/03/YUK/02/YUK/yuk003.ogg"
    yukino "「……そう」"

    voice "audio/voice/03/YUK/02/YUK/yuk004.ogg"
    yukino "「大事な友達からのお誘いだものね。無下にするのは良くないわ」"

    hide head
    voice "audio/voice/03/YUK/02/HA/ha003.ogg"
    hachiman "「ああ」"

    voice "audio/voice/03/YUK/02/HA/ha004.ogg"
    hachiman "「……あとまぁ、暗にお前からも誘われたわけだしな。それも無下にはしたくねぇから」"

    show yukino school_uniform near_right surprised
    with dissolve
    show head yukino school_uniform face_right surprised
    $ kan_face_at(1.6, "yukino near_center avoid")
    voice "audio/voice/03/YUK/02/YUK/yuk005.ogg"
    show yukino speaking
    yukino "「……っ！ ……そ、そう」"
    show yukino -speaking

    hide head
    voice "audio/voice/03/YUK/02/HA/ha005.ogg"
    hachiman "「おう」"

    show yukino school_uniform near_center sad
    with dissolve
    show head yukino school_uniform face_center sad
    voice "audio/voice/03/YUK/02/YUK/yuk006.ogg"
    yukino "「……そう言ってもらえるならよかったわ。実は少しだけ心配していたから……」"

    hide head
    voice "audio/voice/03/YUK/02/HA/ha006.ogg"
    hachiman "「心配？ 何が？」"

    show yukino school_uniform near_center avoid
    with dissolve
    show head yukino school_uniform face_center avoid
    voice "audio/voice/03/YUK/02/YUK/yuk007a.ogg"
    yukino "「その……私としても、あなたも一緒に来てくれたら楽しいだろうなと思って誘いはしたけれど……」"

    show yukino school_uniform near_center sad
    with dissolve
    show head yukino school_uniform face_center sad
    voice "audio/voice/03/YUK/02/YUK/yuk007b.ogg"
    yukino "「一色さんや小町さんも言っていたじゃない。あなたが折れただとか、私が尻に敷くだとか……」"

    hide head
    voice "audio/voice/03/YUK/02/HA/ha007.ogg"
    hachiman "「あー……」"

    show yukino school_uniform near_right annoyed
    with dissolve
    show head yukino school_uniform face_right annoyed
    voice "audio/voice/03/YUK/02/YUK/yuk008.ogg"
    yukino "「だから、あなたに無理強いしてしまったかしらと思って……。いくらパートナーとはいえ、そういうのは良くないと思うから……」"

    hide head
    hachiman "（……こいつ、変なところで気にしいだよな……）"

    voice "audio/voice/03/YUK/02/HA/ha008.ogg"
    hachiman "「いちいちそんなこと気にしなくていいから。本気で嫌なら俺はちゃんと理由言って断る」"

    show yukino school_uniform near_right pout
    with dissolve
    show head yukino school_uniform face_right pout
    voice "audio/voice/03/YUK/02/YUK/yuk009.ogg"
    yukino "「そ、そう……？」"

    hide head
    voice "audio/voice/03/YUK/02/HA/ha009.ogg"
    hachiman "「ああ。だからまぁ、今後も行きたいところとかあったら、誘ってくれ。……嬉しいから」"

    show yukino school_uniform near_right vhappy
    with dissolve
    show head yukino school_uniform face_right vhappy
    voice "audio/voice/03/YUK/02/YUK/yuk010.ogg"
    yukino "「……っ」"

    voice "audio/voice/03/YUK/02/YUK/yuk011.ogg"
    yukino "「……じゃあ、そうする。私もその……あなたと出掛けられるのは、嬉しい……から……」"

    hide head
    voice "audio/voice/03/YUK/02/HA/ha010.ogg"
    hachiman "「っ！ お、おぅ……」"

    hachiman "（こいつ、変なとこで気にしいな上に、変なとこで素直なんだよなぁ……）"

    hachiman "（ほんとめんどくさいし可愛いしめんどくさいな、こいつ……。可愛いが過ぎるだろ、めんどくせぇなほんと……）"

    voice "audio/voice/03/YUK/02/MX/mx000.ogg"
    "ふたり" "「…………」\n「…………」"

    show yukino school_uniform near_right stare
    with dissolve
    show head yukino school_uniform face_right stare
    voice "audio/voice/03/YUK/02/YUK/yuk013.ogg"
    yukino "「……あ、そしたら早速なのだけれど、いいかしら」"

    hide head
    voice "audio/voice/03/YUK/02/HA/ha012.ogg"
    hachiman "「お、おう」"

    show head yukino school_uniform face_right stare
    voice "audio/voice/03/YUK/02/YUK/yuk014.ogg"
    yukino "「明日の夜とかは空いてる……？」"

    hide head
    voice "audio/voice/03/YUK/02/HA/ha013.ogg"
    hachiman "「ああ、空いてるな。空いてない日がないまである」"

    show head yukino school_uniform face_right stare
    voice "audio/voice/03/YUK/02/YUK/yuk015.ogg"
    yukino "「そ、そう……。だったら……」"

    show yukino school_uniform near_right vhappy
    with dissolve
    show head yukino school_uniform face_right vhappy
    voice "audio/voice/03/YUK/02/YUK/yuk016.ogg"
    yukino "「明日、夕飯を食べに来ない？ 《うちに》」"

    hide head
    voice "audio/voice/03/YUK/02/HA/ha014.ogg"
    hachiman "「……うち？」"

    show head yukino school_uniform face_right vhappy
    voice "audio/voice/03/YUK/02/YUK/yuk017.ogg"
    yukino "「ええ、我が家に。もしよかったらって、母が前々から言ってて……」"

    hide head
    voice "audio/voice/03/YUK/02/HA/ha015.ogg"
    hachiman "「えぇぇ……」"

    show yukino school_uniform near_right annoyed
    with dissolve
    voice "audio/voice/03/YUK/02/HA/ha016.ogg"
    hachiman "「……いや、確かに誘ってくれとは言ったけどさ……。いきなりラスボス戦に誘われるとは思わなかったわ……」"

    show head yukino school_uniform face_right annoyed
    voice "audio/voice/03/YUK/02/YUK/yuk018.ogg"
    yukino "「ちなみに、姉さんも参加すると言っていたのだけれど……」"

    hide head
    voice "audio/voice/03/YUK/02/HA/ha017.ogg"
    hachiman "「負けイベント確定じゃん……」"

    show head yukino school_uniform face_right annoyed
    voice "audio/voice/03/YUK/02/YUK/yuk019.ogg"
    yukino "「ごめんなさい……。急な話だし、全然断ってもらっても……」"

    hide head
    voice "audio/voice/03/YUK/02/HA/ha018.ogg"
    hachiman "「……いや、行く」"

    show yukino school_uniform near_right surprised
    with dissolve
    show head yukino school_uniform face_right surprised
    voice "audio/voice/03/YUK/02/YUK/yuk020.ogg"
    yukino "「え……いいの？」"

    hide head
    voice "audio/voice/03/YUK/02/HA/ha019.ogg"
    hachiman "「ああ」"

    voice "audio/voice/03/YUK/02/HA/ha020.ogg"
    hachiman "「元々、俺は負けてばっかの人生だからな。黒星だけですでにプラネタリウムができるレベル。今さら星ひとつ増えたところで、なんの問題もない」"

    show head yukino school_uniform face_right surprised
    $ kan_face_at(1.8, "yukino vhappy")
    voice "audio/voice/03/YUK/02/YUK/yuk021.ogg"
    show yukino speaking
    yukino "「…………。……ふふっ」"
    show yukino -speaking

    voice "audio/voice/03/YUK/02/YUK/yuk022.ogg"
    show yukino speaking
    yukino "「嫌なプラネタリウムね」"
    show yukino -speaking

    hide head
    voice "audio/voice/03/YUK/02/HA/ha021.ogg"
    hachiman "「星は星だ。黒くてもちゃんと輝いてるぞ。ロマンチックだろ」"

    show yukino school_uniform near_right pout
    with dissolve
    show head yukino school_uniform face_right pout
    voice "audio/voice/03/YUK/02/YUK/yuk023.ogg"
    yukino "「どうかしら」"

    hide head
    voice "audio/voice/03/YUK/02/HA/ha022.ogg"
    hachiman "「まぁそれに……こういうのは慣れておかねぇとだしな」"

    show head yukino school_uniform face_right pout
    voice "audio/voice/03/YUK/02/YUK/yuk024.ogg"
    yukino "「？」"

    hide head
    voice "audio/voice/03/YUK/02/HA/ha023.ogg"
    hachiman "「や、ほら、長く付き合ってくなら、今後もこういう機会はたくさんあるだろうから……」"

    show yukino school_uniform near_right surprised
    with dissolve
    show head yukino school_uniform face_right surprised
    voice "audio/voice/03/YUK/02/YUK/yuk025.ogg"
    yukino "「……っ！ そ、そうね……」"

    hide head
    voice "audio/voice/03/YUK/02/HA/ha024.ogg"
    hachiman "「ん……」"

    hachiman "（まぁ、一生経っても慣れることなんてないのかもしれないけど……。そういう生き方を選んだのは俺だからな）"

    voice "audio/voice/03/YUK/02/HA/ha025.ogg"
    hachiman "「お手柔らかにとだけ、伝えておいてくれ」"

    show yukino school_uniform near_right vhappy
    with dissolve
    show head yukino school_uniform face_right vhappy
    voice "audio/voice/03/YUK/02/YUK/yuk026.ogg"
    yukino "「ふふ、なにそれ。まぁ、それとなく伝えておくわ」"

    hide head
    "ふたりで歩くこの道の先に、一体どんな未来が待っているのか……それはわからない。"

    "ただ、温かく心地よい今この瞬間だけは確かなものだから、俺たちは一歩一歩を踏みしめる。"

    "どちらからともなく寄り添い合って、大事に大事に、ゆっくりと。"

    window auto hide
    pause 2.0
    stop music fadeout 1.0
    scene ending blank_a
    with Dissolve(0.7)
    pause 2.4
    scene black
    with Dissolve(0.8)
    pause 3.0
    return
