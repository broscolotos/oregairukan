label ch02_yukino_06_festival:
    play music "audio/bgm/bgm08_morning_comes_over_them_loop.ogg"
    scene bg event_stage day
    with dissolve
    "ショッピングモールの一角が、普段とは異なる装いとなっていた。"

    "広場にはステージが組まれ、周辺にはテントが張られている。"

    "そこかしこにハートやリボンの意匠があしらわれ、ピンクとブラウンを基調としたカラーコーディネートにより、スイートな空間が演出されてた。"

    "バレンタインデーフェスwith千葉、当日である。"

    show yui school_uniform mid_center pout at kan_ch01_stand(960) zorder 3
    with dissolve
    show head yui school_uniform face_center pout
    voice "audio/voice/02/YUK/06/YUI/yui000.ogg"
    yui "「うぅ〜……緊張する……」"

    hide head
    voice "audio/voice/02/YUK/06/HA/ha000.ogg"
    hachiman "「なんでそんなに緊張してんの？ 俺たちが出演するわけじゃないでしょ」"

    show yui school_uniform mid_center sad
    with dissolve
    show head yui school_uniform face_center sad
    voice "audio/voice/02/YUK/06/YUI/yui001.ogg"
    yui "「だ、だって！ 何が起こるかわかんないじゃん！ あんなに一生懸命準備したのに、いざ本番でトラブルとか起きて失敗したらさー！」"

    hide head
    hachiman "（将来、子どものお遊戯会とかでも心配するママさんになりそうだなこいつ……）"

    hachiman "（とはいえ、由比ヶ浜の不安もわかる。俺もうまくいくか信じきれない部分があるし……）"

    voice "audio/voice/02/YUK/06/HA/ha001.ogg"
    hachiman "「……じゃあ念のため機材チェックをもう1回しておくか。裏方の俺たちができることなんて限られてるが、少しは気が紛れるだろ」"

    show yui school_uniform mid_left angry
    with dissolve
    show head yui school_uniform face_left angry
    voice "audio/voice/02/YUK/06/YUI/yui002.ogg"
    yui "「う、うん！ する！ するよ！」"

    hide head
    hachiman "（いや緊張しすぎだから……手滑らせて機材を壊したりしないでね？）"

    voice "audio/voice/02/YUK/06/HA/ha002.ogg"
    hachiman "「……もう出演者側で調整してる機材もあるだろうし、数が合ってるか確認するくらいだぞ？」"

    show head yui school_uniform face_left angry
    voice "audio/voice/02/YUK/06/YUI/yui003.ogg"
    yui "「わ、わかってるし！ ほら、早く行こう！」"

    window hide
    hide head
    scene black
    with Dissolve(0.5)
    pause 1.5
    scene bg sky day
    with Dissolve(0.5)
    play sound "audio/sfx/large-group/se05_300_crowd_murmur.ogg"
    pause 7.5
    scene bg event_stage day
    show yui school_uniform mid_right vhappy at kan_ch01_stand(960) zorder 3
    with Dissolve(0.5)
    show head yui school_uniform face_right vhappy
    voice "audio/voice/02/YUK/06/YUI/yui004.ogg"
    yui "「はー……」"

    voice "audio/voice/02/YUK/06/YUI/yui005.ogg"
    yui "「終わった……」"

    play music "audio/bgm/bgm61_whoever_has_fun_wins_loop.ogg"
    hide head
    voice "audio/voice/02/YUK/06/HA/ha003.ogg"
    hachiman "「あぁ……終わったな。無事に」"

    show yui school_uniform mid_center happy
    with dissolve
    show head yui school_uniform face_center happy
    voice "audio/voice/02/YUK/06/YUI/yui006.ogg"
    yui "「だよね！ あたしたちのステージイベント、大成功だったよね、ヒッキー！」"

    hide head
    voice "audio/voice/02/YUK/06/HA/ha004.ogg"
    hachiman "「おぉ。機材トラブルとかもなかったし、結果オーライだ」"

    play sound "audio/sfx/steps/se00_15_group_walking_toward_2_ringing.ogg"
    show head iroha school_uniform face_center happy
    voice "audio/voice/02/YUK/06/IR/ir000.ogg"
    iroha "「あ、いたいた。おふたりとも、お疲れさまでーす！」"

    show head yukino school_uniform face_right pout
    voice "audio/voice/02/YUK/06/YUK/yuk000.ogg"
    yukino "「お疲れさま」"

    stop sound
    show yukino school_uniform mid_right pout at kan_ch01_stand(960) zorder 3
    show iroha school_uniform mid_center happy at kan_ch01_stand(426) zorder 2
    show yui school_uniform mid_left happy at kan_ch01_stand(1494) zorder 1
    with dissolve
    show head yui school_uniform face_left happy
    voice "audio/voice/02/YUK/06/YUI/yui007.ogg"
    yui "「あ、ゆきのん！ いろはちゃんも！」"

    hide head
    voice "audio/voice/02/YUK/06/HA/ha005.ogg"
    hachiman "「……おう、お疲れ」"

    show head iroha school_uniform face_center happy
    voice "audio/voice/02/YUK/06/IR/ir001.ogg"
    iroha "「演奏会、結構良い感じでしたねー」"

    show head yukino school_uniform face_right pout
    voice "audio/voice/02/YUK/06/YUK/yuk001.ogg"
    yukino "「そうね。私は観客席側にいたけど、お客さんの反応も上々だったわ」"

    show yui school_uniform mid_left vhappy
    with dissolve
    show head yui school_uniform face_left vhappy
    voice "audio/voice/02/YUK/06/YUI/yui008.ogg"
    yui "「本当！？ 良かった〜。あたしたち舞台袖にいたから、お客さんの反応まではちゃんと見られてなくてさ」"

    hide head
    voice "audio/voice/02/YUK/06/HA/ha006.ogg"
    hachiman "「最後にでっけぇ拍手があったんだから十分だろ」"

    show yui school_uniform mid_center sad
    with dissolve
    show head yui school_uniform face_center sad
    voice "audio/voice/02/YUK/06/YUI/yui009.ogg"
    yui "「そうだけど！ それまでは静かに聴いててくれたからわからなかったじゃん！」"

    hide head
    voice "audio/voice/02/YUK/06/HA/ha007.ogg"
    hachiman "「いやノリノリでコーレスとかされても困るでしょ……。PPPHみたいなノリでもないし……」"

    show yui school_uniform mid_right pout
    with dissolve
    show head yui school_uniform face_right pout
    voice "audio/voice/02/YUK/06/YUI/yui010.ogg"
    yui "「ぴ、ぴー、ぴーち？ 桃？」"

    hide head
    voice "audio/voice/02/YUK/06/HA/ha008.ogg"
    hachiman "「桃じゃねぇよ。こいつ、ほんと桃好きだな……」"

    show yui school_uniform mid_center vhappy
    with dissolve
    show head yui school_uniform face_center vhappy
    voice "audio/voice/02/YUK/06/YUI/yui011.ogg"
    yui "「え？ うん、桃好きー。えへへ」"

    show yukino school_uniform mid_right annoyed
    show iroha school_uniform mid_center frown
    with dissolve
    show head yukino school_uniform face_right annoyed
    voice "audio/voice/02/YUK/06/YUK/yuk002.ogg"
    yukino "「…………」"

    show yui school_uniform mid_left happy
    with dissolve
    show head yui school_uniform face_left happy
    voice "audio/voice/02/YUK/06/YUI/yui012.ogg"
    yui "「あ、そういえば小冊子のほうってどんな感じ？」"

    show yukino school_uniform mid_right pout
    show iroha school_uniform mid_center happy
    with dissolve
    show head iroha school_uniform face_center happy
    voice "audio/voice/02/YUK/06/IR/ir002.ogg"
    iroha "「良い感じに捌けてますよー」"

    show head yukino school_uniform face_right pout
    voice "audio/voice/02/YUK/06/YUK/yuk003.ogg"
    yukino "「商工会議所の人たちが目立つ場所に置いてくれたおかげでね」"

    show head iroha school_uniform face_center happy
    voice "audio/voice/02/YUK/06/IR/ir003.ogg"
    iroha "「入り口だけじゃなく、いろんなところに置いてくれてるらしいです！」"

    show yui school_uniform mid_left vhappy
    with dissolve
    show head yui school_uniform face_left vhappy
    voice "audio/voice/02/YUK/06/YUI/yui013.ogg"
    yui "「へぇ、そうなんだね。言われてみると、すれ違うほとんどの人たちが持ってるかも」"

    hide head
    hachiman "（いったい何部刷ったんだろうな……300部くらい？ というか、マジでカップル多くない？ 居心地悪い……）"

    show head hiratsuka coat face_center happy
    voice "audio/voice/02/YUK/06/SIZ/siz000.ogg"
    hiratsuka "「おっ、やってるな」"

    hide yukino
    hide iroha
    hide yui
    show hiratsuka coat mid_center happy at kan_ch01_stand(960) zorder 3
    with dissolve
    show head yui school_uniform face_center happy
    voice "audio/voice/02/YUK/06/YUI/yui014.ogg"
    yui "「あっ、先生！」"

    show head iroha school_uniform face_center happy
    voice "audio/voice/02/YUK/06/IR/ir004.ogg"
    iroha "「いらしてたんですねー」"

    show head hiratsuka coat face_center happy
    voice "audio/voice/02/YUK/06/SIZ/siz001.ogg"
    hiratsuka "「奉仕部の顧問として、部員たちの活動を見るのは当然だろう。それに商工会議所の方々にも挨拶しに行く必要があったからな」"

    show head yukino school_uniform face_right pout
    voice "audio/voice/02/YUK/06/YUK/yuk004.ogg"
    yukino "「お疲れさまです」"

    hide head
    hachiman "（独身の先生にはこんなカップルだらけのイベントなんてツラいだろうに……本当にお疲れさまです……）"

    show head yukino school_uniform face_right pout
    voice "audio/voice/02/YUK/06/YUK/yuk005.ogg"
    yukino "「それで先生、商工会議所の反応はどうでした？」"

    show head hiratsuka coat face_center happy
    voice "audio/voice/02/YUK/06/SIZ/siz002.ogg"
    hiratsuka "「小冊子の出来も良かったし、ステージイベントも盛り上がったからな。大好評だったよ」"

    show head iroha school_uniform face_center vhappy
    voice "audio/voice/02/YUK/06/IR/ir005.ogg"
    iroha "「本当ですか！？ それじゃあ……！」"

    show hiratsuka coat mid_center vhappy
    with dissolve
    show head hiratsuka coat face_center vhappy
    voice "audio/voice/02/YUK/06/SIZ/siz003.ogg"
    hiratsuka "「ああ。学校側にもこの評判は届くはずだから、期待していいと思う」"

    voice "audio/voice/02/YUK/06/SIZ/siz004.ogg"
    hiratsuka "「よく頑張ってくれた。ありがとう」"

    hide hiratsuka
    show yukino school_uniform mid_right stare at kan_ch01_stand(960) zorder 3
    show yui school_uniform mid_left vhappy at kan_ch01_stand(1494) zorder 2
    show iroha school_uniform mid_center frown at kan_ch01_stand(426) zorder 1
    with dissolve
    show head yui school_uniform face_left vhappy
    voice "audio/voice/02/YUK/06/YUI/yui015.ogg"
    yui "「わあ……！ やったね、ゆきのん、ヒッキー！」"

    show head yukino school_uniform face_right stare
    voice "audio/voice/02/YUK/06/YUK/yuk006.ogg"
    yukino "「え、えぇ、そうね」"

    hide head
    voice "audio/voice/02/YUK/06/HA/ha009.ogg"
    hachiman "「……だな」"

    show head yui school_uniform face_left vhappy
    voice "audio/voice/02/YUK/06/YUI/yui016.ogg"
    yui "「……うん。だよ！」"

    show head iroha school_uniform face_center frown
    voice "audio/voice/02/YUK/06/IR/ir006.ogg"
    iroha "「…………」"

    show head hiratsuka coat face_center happy
    voice "audio/voice/02/YUK/06/SIZ/siz005.ogg"
    hiratsuka "「ともあれ仕事もひと段落したし、撤収まで時間があるだろう。会場を見て回ってみるのもいいんじゃないか？」"

    show yui school_uniform mid_left happy
    with dissolve
    show head yui school_uniform face_left happy
    voice "audio/voice/02/YUK/06/YUI/yui017.ogg"
    yui "「あ、そうしよそうしよ！ みんなで一緒に回ろうよ！ ね！？」"

    show iroha school_uniform mid_center vhappy
    with dissolve
    show head iroha school_uniform face_center vhappy
    voice "audio/voice/02/YUK/06/IR/ir007.ogg"
    iroha "「はいはーい！ 賛成です！」"

    show yukino school_uniform mid_center pout
    with dissolve
    show head yukino school_uniform face_center pout
    voice "audio/voice/02/YUK/06/YUK/yuk007.ogg"
    yukino "「……では、そうしましょうか」"

    hide head
    voice "audio/voice/02/YUK/06/HA/ha010.ogg"
    hachiman "「俺は……」"

    hide yukino
    hide iroha
    show yui school_uniform mid_center happy at kan_ch01_stand(960) zorder 3
    with dissolve
    show head yui school_uniform face_center happy
    voice "audio/voice/02/YUK/06/YUI/yui018.ogg"
    yui "「じゃあ、ヒッキーが行くとこ決めて！」"

    hide head
    voice "audio/voice/02/YUK/06/HA/ha011.ogg"
    hachiman "「ちょっと？ まだ返事してないんだけど……」"

    show yui school_uniform mid_center frown
    with dissolve
    show head yui school_uniform face_center frown
    $ kan_face_at(2.2, "yui happy")
    voice "audio/voice/02/YUK/06/YUI/yui019.ogg"
    show yui speaking
    yui "「行ーくーの！ ほらほら、どこ行く？」"
    show yui -speaking

    hide head
    voice "audio/voice/02/YUK/06/HA/ha012.ogg"
    hachiman "「えぇ……俺が決めるの？ 付いていくほうが楽なんだけど？」"

    hide yui
    show iroha school_uniform mid_center happy at kan_ch01_stand(960) zorder 3
    with dissolve
    show head iroha school_uniform face_center happy
    voice "audio/voice/02/YUK/06/IR/ir008.ogg"
    iroha "「どこでもいいですよ？ 先輩が行きたいとこにしましょ」"

    hide head
    voice "audio/voice/02/YUK/06/HA/ha013.ogg"
    hachiman "「え〜？ ほんとにござるか〜？ あとで……あ、ふーん。ここがいいと思ったんですね。なんか、思ってたのと違いました。とか言わない？」"

    show iroha school_uniform mid_right happy
    with dissolve
    show head iroha school_uniform face_right happy
    voice "audio/voice/02/YUK/06/IR/ir009.ogg"
    iroha "「まぁ言いますけど」"

    show head yui school_uniform face_center surprised
    voice "audio/voice/02/YUK/06/YUI/yui020.ogg"
    yui "「言わない！？」"

    show yukino school_uniform mid_right pout at kan_ch01_stand(960) zorder 3
    show iroha school_uniform mid_center happy at kan_ch01_stand(426) zorder 2
    show yui school_uniform mid_center happy at kan_ch01_stand(1494) zorder 1
    with dissolve
    hide head
    hachiman "（まぁ、どこ行くにしても文句言われるってわかってるなら逆に気は楽だな……）"

    hachiman "（それじゃ、どこに行くか……）" (interact=False)
    $ kan_story_choices[KanPrompt.FINALE.value] = kan_story_cards(KAN_YUKINO_06_CARDS)

    return
