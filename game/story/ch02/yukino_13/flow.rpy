label ch02_yukino_13:
    window auto hide
    play ambient "audio/sfx/steps/se00_17l_running_long_2_loop.ogg" loop
    play music "audio/bgm/bgm22_youth_comes_with_quarrels_loop.ogg"
    scene bg sky evening
    with dissolve
    voice "audio/voice/02/YUK/13/HA/ha000.ogg"
    hachiman "「はぁ……はぁ……はぁ……っ」"

    "彼女の姿を求めて、俺は会場を走る。"

    "我ながらなんとも迂遠で、ひどく気持ち悪いことをしている自覚はある。"

    "本当はたったひと言いえばいい。"

    "たった2文字言えばいい。"

    "けれど、彼女はそれを受け入れないだろう。"

    "受け入れてほしくなどない。"

    "そも、たったひと言、たった2文字になど押し込めたくないのだ。"

    "そんな単純な感情じゃない。たったひと言で伝えられる感情が含まれていることは否定しない。けど、それをひとつの枠に押し込めてしまえば、きっと嘘になる。"

    "だから、いくつもいくつも言葉を重ねて、死ぬほど理屈をこねくり回して、理由から状況から環境から全部揃えて、互いの言い訳も逃げ道も外堀も全部潰して。"

    "——ありったけの全部を、俺が持つものすべてを押し付けたい。"

    voice "audio/voice/02/YUK/13/HA/ha001.ogg"
    hachiman "「はぁっ……はぁ……！」"

    "急ぐ足は止まらず、荒い息を整えず、滴る汗もそのままに、走り続けて、俺はようやく彼女を見つけた。"

    stop ambient
    voice "audio/voice/02/YUK/13/HA/ha002.ogg"
    hachiman "「一色！」"

    window auto hide
    pause 0.7
    scene bg event_stage evening
    show iroha school_uniform mid_center surprised at kan_ch01_stand(960) zorder 3
    with dissolve
    "人目もはばからず、名前を呼ぶと、ずっと探していた彼女、一色いろはは驚きに身を竦ませた。"

    show head iroha school_uniform face_center surprised
    voice "audio/voice/02/YUK/13/IR/ir000.ogg"
    iroha "「うわ、びっくりした……なんですか急に……。どうでもいいですけど、先輩、めっちゃはぁはぁ言ってますね、どうしたんです？」"

    hide head
    voice "audio/voice/02/YUK/13/HA/ha003.ogg"
    hachiman "「いや、まぁ、いろいろ、あって、な……」"

    voice "audio/voice/02/YUK/13/HA/ha004.ogg"
    hachiman "「このイベントって何時までだ？ 俺らが完全撤収するまであとどんくらい余裕ある？」"

    show iroha school_uniform mid_center worried
    with dissolve
    show head iroha school_uniform face_center worried
    voice "audio/voice/02/YUK/13/IR/ir001.ogg"
    iroha "「はぁ？ はぁ……」"

    show iroha school_uniform mid_left sad
    with dissolve
    hide head
    "一色は面倒そうにスマホを取り出し、時間を確認する。"

    show iroha school_uniform mid_center frown
    with dissolve
    show head iroha school_uniform face_center frown
    voice "audio/voice/02/YUK/13/IR/ir002.ogg"
    iroha "「まぁ、あと1時間ってところですかね……」"

    hide head
    voice "audio/voice/02/YUK/13/HA/ha005.ogg"
    hachiman "「そうか……」"

    "聞いた瞬間、すぐさまスマホで時刻表を調べ、おおよその算段をつける。"

    "ショッピングモールの最寄り駅からディスティニーランドまで、電車でだいたい30分。"

    "例のアレはパーク入り口前のショップでも売っているはずだ。であれば、そこでの所要時間は30分程度で済むだろう。"

    "諸々込みで往復1時間半、できることなら2時間は欲しい。"

    "俺たちの完全撤収、解散時間には少々間に合いそうにない。"

    "となれば——"

    voice "audio/voice/02/YUK/13/HA/ha006.ogg"
    hachiman "「……一色、頼みがある」"

    show iroha school_uniform mid_center vhappy
    with dissolve
    show head iroha school_uniform face_center vhappy
    voice "audio/voice/02/YUK/13/IR/ir003.ogg"
    iroha "「絶対嫌です♥」"

    hide head
    voice "audio/voice/02/YUK/13/HA/ha007.ogg"
    hachiman "「えぇ……、なにその素敵なお返事ぃ……。せめて聞いてくれないの？」"

    show iroha school_uniform mid_right sad
    with dissolve
    show head iroha school_uniform face_right sad
    voice "audio/voice/02/YUK/13/IR/ir004.ogg"
    iroha "「だって、そういう顔した時の先輩、絶対めんどくさいこと言いますし……」"

    hide head
    voice "audio/voice/02/YUK/13/HA/ha008.ogg"
    hachiman "「まぁ、そうだが……。それでも、お前にしか頼めないことなんだ」"

    show head iroha school_uniform face_right sad
    $ kan_face_at(9.8, "iroha mid_center frown")
    voice "audio/voice/02/YUK/13/IR/ir005.ogg"
    show iroha speaking
    iroha "「……。はぁ、めんどくさいけどしょうがないですね……。断るともっとめんどくさいことになりそうだし……。いいですよ、なんですか？」"
    show iroha -speaking

    hide head
    voice "audio/voice/02/YUK/13/HA/ha009.ogg"
    hachiman "「すまん、助かる。……その、完全撤収の時間、引き延ばせるか。30分……できれば1時間くらい引き延ばしてくれるとありがたいんだが」"

    show iroha school_uniform mid_center sad
    with dissolve
    show head iroha school_uniform face_center sad
    voice "audio/voice/02/YUK/13/IR/ir006.ogg"
    iroha "「え、わたし、早く帰りたかったんですけど……」"

    hide head
    voice "audio/voice/02/YUK/13/HA/ha010.ogg"
    hachiman "「でしょうね。清々しいくらいのクズ回答には共感しかないが、今日だけはちょっと我慢してくんない？」"

    show iroha school_uniform mid_center frown
    with dissolve
    show head iroha school_uniform face_center frown
    voice "audio/voice/02/YUK/13/IR/ir007.ogg"
    iroha "「んー……、まぁ、わたしはいいんですけど……。さすがに理由もなくみんなを拘束するのはちょっと厳しいですね……」"

    voice "audio/voice/02/YUK/13/IR/ir008.ogg"
    iroha "「タイムスケジュールは商工会議所側が切ってるんでよっぽどじゃないと動かせないです。かといって、だらだら仕事して引き延ばすのも外聞悪いですし……」"

    hide head
    voice "audio/voice/02/YUK/13/HA/ha011.ogg"
    hachiman "「なんとか適当こいて、どうにかできないか。生徒会とか他の連中は帰してもらって構わない。奉仕部だけ引き留めてくれればいい」"

    show head iroha school_uniform face_center frown
    voice "audio/voice/02/YUK/13/IR/ir009.ogg"
    iroha "「奉仕部だけ……。なるほど、そうですか……」"

    show iroha school_uniform mid_center happy
    with dissolve
    show head iroha school_uniform face_center happy
    voice "audio/voice/02/YUK/13/IR/ir010.ogg"
    iroha "「まぁ、いいですよ。それなら、なんとかします」"

    hide head
    voice "audio/voice/02/YUK/13/HA/ha012.ogg"
    hachiman "「すまん、助かる」"

    play sound "audio/sfx/steps/se00_29_step_2.ogg"
    scene black
    with wipe_right_soft
    show head iroha school_uniform face_center surprised
    voice "audio/voice/02/YUK/13/IR/ir011.ogg"
    iroha "「あ、ちょっと」"

    window auto hide
    pause 0.5
    scene bg event_stage evening
    show iroha school_uniform mid_center frown at kan_ch01_stand(960) zorder 3
    with wipe_left_soft
    show head iroha school_uniform face_center frown
    voice "audio/voice/02/YUK/13/IR/ir012.ogg"
    iroha "「理由、お伺いしておきませんと。可愛い後輩に無茶ぶりしたんですから、それくらい聞かせてください」"

    hide head
    voice "audio/voice/02/YUK/13/HA/ha013.ogg"
    hachiman "「急いでるんだけど……。あの、電車来ちゃう……」"

    show head iroha school_uniform face_center frown
    voice "audio/voice/02/YUK/13/IR/ir013.ogg"
    iroha "「…………」"

    hide head
    "俺がへどもど言い訳しても、一色の険しい視線は揺るがない。"

    "言うまで解放する気がないのは表情から見て取れた。"

    voice "audio/voice/02/YUK/13/HA/ha014.ogg"
    hachiman "「……はぁ」"

    voice "audio/voice/02/YUK/13/HA/ha015.ogg"
    hachiman "「……男の甲斐性、見せるんだよ」"

    show iroha school_uniform mid_center sad
    with dissolve
    show head iroha school_uniform face_center sad
    voice "audio/voice/02/YUK/13/IR/ir014.ogg"
    iroha "「は？」"

    hide head
    voice "audio/voice/02/YUK/13/HA/ha016.ogg"
    hachiman "「じゃ、悪いけど頼むな」"

    window auto hide
    play sound "audio/sfx/steps/se00_01_running_away_2.ogg"
    pause 1.8
    show head iroha school_uniform face_center sad
    voice "audio/voice/02/YUK/13/IR/ir015.ogg"
    iroha "「……なんですかそれ、意味わかんない」"

    show iroha school_uniform mid_left happy
    with dissolve
    show head iroha school_uniform face_left happy
    voice "audio/voice/02/YUK/13/IR/ir016.ogg"
    iroha "「けど……ちょっと、かっこいいじゃないですか」"

    hide head
    stop music fadeout 1.0
    scene black
    with Dissolve(0.5)
    pause 1.5
    return
