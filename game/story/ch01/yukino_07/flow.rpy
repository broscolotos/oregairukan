label ch01_yukino_07:
    window auto hide
    play music "audio/bgm/bgm61_whoever_has_fun_wins_loop.ogg"
    scene bg theme_park_street night
    show yui coat mid_right happy at kan_ch01_stand(960) zorder 3
    with dissolve
    show head yui coat face_right happy
    voice "audio/voice/01/YUK/07/YUI/yui000.ogg"
    yui "「パレード、すごかったね！ バレンタイン仕様になっててさ！」"

    hide head
    voice "audio/voice/01/YUK/07/HA/ha000.ogg"
    hachiman "「ああ。あの人の多さは勘弁してほしかったが……」"

    show yui coat mid_right vhappy
    with dissolve
    show head yui coat face_right vhappy
    voice "audio/voice/01/YUK/07/YUI/yui001.ogg"
    yui "「あはは。それはあたしもちょっと思ったかも……。でも、それだけ人気あるってことだし、記事にしたらめっちゃウケそうだよね！」"

    hide head
    voice "audio/voice/01/YUK/07/HA/ha001.ogg"
    hachiman "「そういや、雪ノ下たちはどこいるって？」"

    show yui coat mid_center happy
    with dissolve
    show head yui coat face_center happy
    voice "audio/voice/01/YUK/07/YUI/yui002.ogg"
    yui "「えっとね……メインゲートに向かってるから、そこで落ち合おうって」"

    hide head
    voice "audio/voice/01/YUK/07/HA/ha002.ogg"
    hachiman "「そうか。じゃ行くか」"

    show head yui coat face_center happy
    voice "audio/voice/01/YUK/07/YUI/yui003.ogg"
    yui "「うん！」"

    play ambient "audio/sfx/steps/se00_18l_walking_long_1_ringing_loop.ogg" loop
    window auto hide
    scene black
    with wipe_right_soft
    pause 1.4
    stop ambient fadeout 0.5
    scene bg theme_park_street night
    show hayama winter_coat far_center happy at kan_ch01_stand(759) zorder 3
    show yumiko coat far_center happy at kan_ch01_stand(1161) zorder 2
    show ebina coat far_center happy at kan_ch01_stand(300) zorder 1
    show tobe coat far_center happy at kan_ch01_stand(1620) zorder 0
    with wipe_right_soft
    show head hayama winter_coat face_center happy
    voice "audio/voice/01/YUK/07/HY/hy000.ogg"
    hayama "「……お、来たみたいだな」"

    show head yui coat face_right happy
    voice "audio/voice/01/YUK/07/YUI/yui004.ogg"
    yui "「ごめーん！ みんなお待たせー！」"

    show head yumiko coat face_center happy
    voice "audio/voice/01/YUK/07/MIU/mxu000.ogg"
    yumiko "「あーしらも今来たばっかだから」"

    show head tobe coat face_center happy
    voice "audio/voice/01/YUK/07/TO/to000.ogg"
    tobe "「うぇーい、結衣、おつかれー！ や、俺らもめっちゃ取材してきて？ 撮れ高マジエグいわー！」"

    hide head
    hachiman "（撮れ高…？ おい、まさか動画で撮ってねぇだろうな……？）"

    show head ebina coat face_center happy
    voice "audio/voice/01/YUK/07/EB/eb000.ogg"
    ebina "「わたしも個人的に撮っておいたから、あとで結衣に送っておくね」"

    show head yui coat face_center vhappy
    voice "audio/voice/01/YUK/07/YUI/yui005.ogg"
    yui "「うん、ありがと！」"

    show ebina coat far_left happy
    with dissolve
    show head ebina coat face_left happy
    voice "audio/voice/01/YUK/07/EB/eb001.ogg"
    ebina "「あ、ヒキタニくんにもたくさん撮っておいてあげたからね！ 隼人くんのプライベートショット！」"

    hide head
    voice "audio/voice/01/YUK/07/HA/ha003.ogg"
    hachiman "「いらねぇ……」"

    voice "audio/voice/01/YUK/07/HA/ha004.ogg"
    hachiman "「まぁ、使う使わないはあとで考えるとして、とりあえず今日撮った写真は1箇所に集めて共有できるようにしておいたほうが良さそうだな」"

    hide hayama
    hide yumiko
    hide ebina
    hide tobe
    show iroha coat mid_center happy at kan_ch01_stand(960) zorder 3
    with dissolve
    show head iroha coat face_center happy
    voice "audio/voice/01/YUK/07/IR/ir000.ogg"
    iroha "「ですね。じゃあわたしに送ってください。皆さんからいただいた写真をまとめて、週明けには選定ができるようにしておきますんで」"

    hide head
    voice "audio/voice/01/YUK/07/HA/ha005.ogg"
    hachiman "「悪い、助かる」"

    show head iroha coat face_center happy
    voice "audio/voice/01/YUK/07/IR/ir001.ogg"
    iroha "「いえいえー」"

    show head yui coat face_center surprised
    voice "audio/voice/01/YUK/07/YUI/yui006.ogg"
    yui "「あれ？ そういえばゆきのんは？」"

    show iroha coat mid_center worried
    with dissolve
    show head iroha coat face_center worried
    voice "audio/voice/01/YUK/07/IR/ir002.ogg"
    iroha "「あー……。雪ノ下先輩は……」"

    hide head
    hachiman "（ん？ なんか微妙に歯切れ悪いな……。なんかあったのか？）"

    play sound "audio/sfx/steps/se00_07_walking_toward_2_ringing.ogg"
    show head yukino coat face_right pout
    voice "audio/voice/01/YUK/07/YUK/yuk000.ogg"
    yukino "「ごめんなさい。遅くなったわ」"

    stop sound
    hide iroha
    show yukino coat mid_right pout at kan_ch01_stand(552) zorder 3
    show yui coat mid_left angry at kan_ch01_stand(1368) zorder 2
    with dissolve
    show head yui coat face_left angry
    voice "audio/voice/01/YUK/07/YUI/yui007.ogg"
    yui "「ゆきのん！ 体調平気？ もうだいじょぶ？」"

    show yukino coat mid_center sad
    with dissolve
    show head yukino coat face_center sad
    voice "audio/voice/01/YUK/07/YUK/yuk001.ogg"
    yukino "「……。え、ええ……」"

    show yukino coat mid_right pout
    with dissolve
    show head yukino coat face_right pout
    voice "audio/voice/01/YUK/07/YUK/yuk002.ogg"
    yukino "「……問題ないわ。ありがとう。取材、任せてしまってごめんなさいね」"

    show yui coat mid_left vhappy
    with dissolve
    show head yui coat face_left vhappy
    voice "audio/voice/01/YUK/07/YUI/yui008.ogg"
    yui "「全然！ 気にしないで」"

    show head iroha coat face_right frown
    voice "audio/voice/01/YUK/07/IR/ir003.ogg"
    iroha "「…………」"

    show head yukino coat face_right pout
    voice "audio/voice/01/YUK/07/YUK/yuk003.ogg"
    yukino "「それよりも、首尾はどう？」"

    show head yui coat face_left vhappy
    voice "audio/voice/01/YUK/07/YUI/yui009.ogg"
    yui "「バッチリ！」"

    hide head
    voice "audio/voice/01/YUK/07/HA/ha006.ogg"
    hachiman "「まぁ、押さえるところはちゃんと押さえてきたと思う」"

    show yukino coat mid_center pout
    with dissolve
    show head yukino coat face_center pout
    voice "audio/voice/01/YUK/07/YUK/yuk004.ogg"
    yukino "「そう……では、記事用の素材集めに問題はないという認識で良さそうね」"

    show yukino coat mid_right vhappy
    with dissolve
    show head yukino coat face_right vhappy
    voice "audio/voice/01/YUK/07/YUK/yuk005.ogg"
    yukino "「ふたりとも、ありがとう。お疲れさま」"

    show head yui coat face_left vhappy
    voice "audio/voice/01/YUK/07/YUI/yui010.ogg"
    yui "「うん！」"

    show yui coat mid_left happy
    with dissolve
    show head yui coat face_left happy
    voice "audio/voice/01/YUK/07/YUI/yui011.ogg"
    yui "「あ、ていうかゆきのんも見た！？ パレードのパンさん！ リボンでラッピングされてて可愛かったねー！」"

    show yukino coat mid_right pout
    with dissolve
    show head yukino coat face_right pout
    voice "audio/voice/01/YUK/07/YUK/yuk006.ogg"
    yukino "「…………」"

    show head yui coat face_left happy
    $ kan_face_at(6.4, "yui mid_center")
    voice "audio/voice/01/YUK/07/YUI/yui012.ogg"
    show yui speaking
    yui "「これ見て、ゆきのんも大喜びしてるだろうねー。って、ヒッキーとも話してたの！ ね？」"
    show yui -speaking

    hide head
    voice "audio/voice/01/YUK/07/HA/ha007.ogg"
    hachiman "「ああ」"

    show yukino coat mid_right frown
    with dissolve
    show head yukino coat face_right frown
    voice "audio/voice/01/YUK/07/YUK/yuk007.ogg"
    yukino "「……そう」"

    show yukino coat mid_right vhappy
    with dissolve
    show head yukino coat face_right vhappy
    voice "audio/voice/01/YUK/07/YUK/yuk008.ogg"
    yukino "「ええ、私も見たわ」"

    voice "audio/voice/01/YUK/07/YUK/yuk009.ogg"
    yukino "「ちゃんと写真にも収めたから、安心してちょうだい」"

    show head iroha coat face_right sad
    voice "audio/voice/01/YUK/07/IR/ir004.ogg"
    iroha "「…………」"

    show yui coat mid_left pout
    with dissolve
    show head yui coat face_left pout
    voice "audio/voice/01/YUK/07/YUI/yui013.ogg"
    yui "「……ゆきのん？」"

    show yukino coat mid_right annoyed
    with dissolve
    hide head
    hachiman "（雪ノ下、まだ疲れてる……ってだけじゃなさそうだな……）"

    hachiman "（パンさんの話にも乗らない……というより、あえて乗ってこないって感じだ。言葉だけ上滑りするような……、なんか、こういう距離感、今までにも……）"

    play music "audio/bgm/bgm57_iroha_incalculably_cute_loop.ogg"
    hide yukino
    hide yui
    show iroha coat mid_center vhappy at kan_ch01_stand(960) zorder 3
    with dissolve
    show head iroha coat face_center vhappy
    voice "audio/voice/01/YUK/07/IR/ir005.ogg"
    iroha "「そ・れ・で・は〜、全員揃ったことですし、ひとまず駅に向かいましょうか！」"

    show head tobe coat face_center surprised
    voice "audio/voice/01/YUK/07/TO/to001.ogg"
    tobe "「ちょーちょーちょー、これって直で帰る感じ？ お開き的な雰囲気？」"

    show iroha coat mid_center happy
    with dissolve
    show head iroha coat face_center happy
    voice "audio/voice/01/YUK/07/IR/ir006.ogg"
    iroha "「ですよ。ほら行きましょ」"

    hide iroha
    show tobe coat mid_center worried at kan_ch01_stand(960) zorder 3
    with dissolve
    show head tobe coat face_center worried
    voice "audio/voice/01/YUK/07/TO/to002.ogg"
    tobe "「それはないでしょー。や、なんつーの？ まだ今日1日の余韻に浸ってたいっていうか？ みんなとの別れが名残惜しいっていうか？ そういうバイブスでいんの俺だけ？」"

    show head iroha coat face_left annoyed
    voice "audio/voice/01/YUK/07/IR/ir007.ogg"
    iroha "「は？」"

    show hayama winter_coat mid_center happy at kan_ch01_stand(552) zorder 3
    show tobe coat mid_center worried at kan_ch01_stand(1368) zorder 2
    with dissolve
    show head hayama winter_coat face_center happy
    voice "audio/voice/01/YUK/07/HY/hy001.ogg"
    hayama "「なんだ戸部、まだ遊び足りないのか？」"

    show tobe coat mid_center happy
    with dissolve
    show head tobe coat face_center happy
    voice "audio/voice/01/YUK/07/TO/to003.ogg"
    tobe "「それだわー！ このまま帰んの、なんか寂しくね？」"

    hide hayama
    hide tobe
    show yui coat mid_center pout at kan_ch01_stand(552) zorder 3
    show iroha coat mid_center sad at kan_ch01_stand(1368) zorder 2
    with dissolve
    show head yui coat face_center pout
    voice "audio/voice/01/YUK/07/YUI/yui014.ogg"
    yui "「え〜？ これからまたどっか行くの……？」"

    show iroha coat mid_center happy
    with dissolve
    show head iroha coat face_center happy
    voice "audio/voice/01/YUK/07/IR/ir008.ogg"
    iroha "「戸部先輩はそうみたいです。わたしたちは帰りましょっか♪」"

    show head tobe coat face_center surprised
    voice "audio/voice/01/YUK/07/TO/to004.ogg"
    tobe "「ちょっとー！ いろはす〜！ まだ話し合いの途中だべ〜！？」"

    hide yui
    hide iroha
    show yumiko coat mid_center unimpressed at kan_ch01_stand(960) zorder 3
    with dissolve
    show head yumiko coat face_center unimpressed
    voice "audio/voice/01/YUK/07/MIU/mxu001.ogg"
    yumiko "「戸部うるさい。っつーか疲れたし、寒くない？ あーし帰るわ」"

    hide yumiko
    show tobe coat mid_center sad at kan_ch01_stand(960) zorder 3
    with dissolve
    show head tobe coat face_center sad
    voice "audio/voice/01/YUK/07/TO/to005.ogg"
    tobe "「……えっと〜？ 半々、か……？」"

    hide head
    hachiman "（どこがだよ……反対多数で否決だろ……）"

    show hayama winter_coat mid_right relieved at kan_ch01_stand(552) zorder 3
    show tobe coat mid_center sad at kan_ch01_stand(1368) zorder 2
    with dissolve
    show head hayama winter_coat face_right relieved
    voice "audio/voice/01/YUK/07/HY/hy002.ogg"
    hayama "「ハァ、仕方ないな。戸部、俺が付き合うよ」"

    show tobe coat mid_center vhappy
    with dissolve
    show head tobe coat face_center vhappy
    voice "audio/voice/01/YUK/07/TO/to006.ogg"
    tobe "「隼人くぅ〜ん！」"

    show hayama winter_coat mid_right happy
    with dissolve
    show head hayama winter_coat face_right happy
    voice "audio/voice/01/YUK/07/HY/hy003.ogg"
    hayama "「ただ、俺もさすがに疲れてはいる。だから、どうだろう。岩盤浴に寄ってかないか？ この近くにあるんだ」"

    show head tobe coat face_center vhappy
    voice "audio/voice/01/YUK/07/TO/to007.ogg"
    tobe "「その案いただきゃす☆」"

    hide hayama
    hide tobe
    show yui coat mid_center happy at kan_ch01_stand(552) zorder 3
    show iroha coat mid_center happy at kan_ch01_stand(1368) zorder 2
    with dissolve
    show head yui coat face_center happy
    voice "audio/voice/01/YUK/07/YUI/yui015.ogg"
    yui "「あー、岩盤浴。それならいいかも」"

    show head iroha coat face_center happy
    voice "audio/voice/01/YUK/07/IR/ir009.ogg"
    iroha "「それバッチリです葉山先輩！」"

    hide yui
    hide iroha
    show yumiko coat mid_center happy at kan_ch01_stand(1368) zorder 3
    show ebina coat mid_center happy at kan_ch01_stand(552) zorder 2
    with dissolve
    show head yumiko coat face_center happy
    voice "audio/voice/01/YUK/07/MIU/mxu002.ogg"
    yumiko "「うん。身体温まるし、隼人が行くならあーしも行く」"

    show head ebina coat face_center happy
    $ kan_face_at(6.7, "ebina worried")
    voice "audio/voice/01/YUK/07/EB/eb002.ogg"
    show ebina speaking
    ebina "「岩盤浴かぁ〜。じゃ、わたしも行こうかな。愚腐腐……、男ふたり、蒸された密室、何事も起きないはずがなく……」"
    show ebina -speaking

    hide yumiko
    hide ebina
    show hayama winter_coat mid_center happy at kan_ch01_stand(960) zorder 3
    with dissolve
    hide head
    hachiman "（否決があっさり覆された、だと！？ 葉山め、なんて余計なことを……）"

    hachiman "（……と、言いたいところだが、岩盤浴はいいな。最高だ。やだもう葉山君たら素敵……）"

    hachiman "（1日中歩き回って疲れた身体を癒やすのに、風呂以上の最適なものがあるだろうか？ いやない）"

    show head hayama winter_coat face_center happy
    voice "audio/voice/01/YUK/07/HY/hy004.ogg"
    hayama "「比企谷はどうする？」"

    hide head
    voice "audio/voice/01/YUK/07/HA/ha008a.ogg"
    hachiman "「行く。っていうかこの近くならあそこのスパ銭だよな。ならサウナも入れ。ていうか俺は入る」"

    voice "audio/voice/01/YUK/07/HA/ha008b.ogg"
    hachiman "「ケロサウナのクオリティが高いから絶対体験したほうがいい。潮風浴びる外気浴で整い散らかす羽目になる」"

    voice "audio/voice/01/YUK/07/HA/ha009.ogg"
    hachiman "「あ、会員カード作ったほうがいいぞ。ぜひおすすめ」"

    show hayama winter_coat mid_center relieved
    with dissolve
    show head hayama winter_coat face_center relieved
    voice "audio/voice/01/YUK/07/HY/hy005.ogg"
    hayama "「あ、ああ……」"

    hide hayama
    show yui coat mid_center unimpressed at kan_ch01_stand(552) zorder 3
    show iroha coat mid_center sad at kan_ch01_stand(1368) zorder 2
    with dissolve
    show head yui coat face_center unimpressed
    voice "audio/voice/01/YUK/07/YUI/yui016.ogg"
    yui "「めっちゃ早口……」"

    show head iroha coat face_center sad
    voice "audio/voice/01/YUK/07/IR/ir010.ogg"
    iroha "「電車とか好きそう」"

    hide head
    voice "audio/voice/01/YUK/07/HA/ha010.ogg"
    hachiman "「ちょっと？ 禁止カードやめて？」"

    hide yui
    hide iroha
    show hayama winter_coat mid_center happy at kan_ch01_stand(960) zorder 3
    with dissolve
    show head hayama winter_coat face_center happy
    voice "audio/voice/01/YUK/07/HY/hy006.ogg"
    hayama "「……意外だな。君がそこまで乗り気なんて」"

    hide head
    voice "audio/voice/01/YUK/07/HA/ha011.ogg"
    hachiman "「は？ 別に意外じゃねぇだろ。サウナ行くのに、乗り気じゃない奴とかいるの？」"

    show hayama winter_coat mid_center sad
    with dissolve
    show head hayama winter_coat face_center sad
    $ kan_face_at(6.5, "hayama mid_right happy")
    voice "audio/voice/01/YUK/07/HY/hy007.ogg"
    show hayama speaking
    hayama "「普通にいるだろ……。そもそもメインはサウナじゃなくて岩盤浴なんだけどな……。あ、雪ノ下さんは？ どうする？」"
    show hayama -speaking

    show head yukino coat face_left annoyed
    voice "audio/voice/01/YUK/07/YUK/yuk010.ogg"
    yukino "「私は……遠慮するわ」"

    hide hayama
    show yukino coat mid_left annoyed at kan_ch01_stand(552) zorder 3
    show yui coat mid_left frown at kan_ch01_stand(1368) zorder 2
    with dissolve
    show head yui coat face_left frown
    voice "audio/voice/01/YUK/07/YUI/yui017.ogg"
    yui "「えー、ゆきのんも行こうよ〜！」"

    show yukino coat mid_right annoyed
    with dissolve
    show head yukino coat face_right annoyed
    voice "audio/voice/01/YUK/07/YUK/yuk011.ogg"
    yukino "「……ごめんなさい。今日は早く帰りたい気分なの。少し、疲れているし」"

    show yui coat mid_left sad
    with dissolve
    show head yui coat face_left sad
    $ kan_face_at(1.8, "yui happy")
    voice "audio/voice/01/YUK/07/YUI/yui018.ogg"
    show yui speaking
    yui "「そっか……。あ、やっぱあたしもやめとこっかな！ 確かになんか今日疲れたかもだし」"
    show yui -speaking

    show head yukino coat face_right annoyed
    voice "audio/voice/01/YUK/07/YUK/yuk012.ogg"
    yukino "「い、いえ、私に合わせなくても……」"

    hide yukino
    hide yui
    show hayama winter_coat mid_center happy at kan_ch01_stand(552) zorder 3
    show yumiko coat mid_center happy at kan_ch01_stand(1368) zorder 2
    with dissolve
    show head yumiko coat face_center happy
    voice "audio/voice/01/YUK/07/MIU/mxu003.ogg"
    yumiko "「隼人〜、その岩盤浴ってどんなとこなの？」"

    show head hayama winter_coat face_center happy
    voice "audio/voice/01/YUK/07/HY/hy008.ogg"
    hayama "「あぁ、スーパー銭湯の中にあってね、イメージキャラクターの猫が館内のあちこちにあしらわれているらしい。女性客の人気も高いって聞いたな」"

    hide hayama
    hide yumiko
    show yukino coat mid_center pout at kan_ch01_stand(960) zorder 3
    with dissolve
    show head yukino coat face_center pout
    voice "audio/voice/01/YUK/07/YUK/yuk013.ogg"
    yukino "「……行くわ」"

    hide head
    hachiman "（えぇ……高速掌返し……。んもう、ほんとに猫大好きフリスキーなんだから……）"

    hide yukino
    show hayama winter_coat mid_center happy at kan_ch01_stand(960) zorder 3
    with dissolve
    show head hayama winter_coat face_center happy
    voice "audio/voice/01/YUK/07/HY/hy009.ogg"
    hayama "「決まりだな。それじゃあ行こうか」"

    play sound "audio/sfx/steps/se00_11_group_walking_away_2_ringing.ogg"
    scene bg sky night
    with dissolve
    show head yui coat face_right happy
    voice "audio/voice/01/YUK/07/YUI/yui019.ogg"
    yui "「岩盤浴か〜。楽しみだね、ゆきのん！」"

    show head yukino coat face_right frown
    voice "audio/voice/01/YUK/07/YUK/yuk014.ogg"
    yukino "「え、えぇ、そうね……」"

    hide head
    voice "audio/voice/01/YUK/07/HA/ha012.ogg"
    hachiman "「…………」"

    hachiman "（成り行き上決まったが……この男女混合のメンツで岩盤浴か……）"

    hachiman "（待てよ？ 岩盤浴って確か、男女一緒に入るとこも多いよな……？）"

    hachiman "（ということは……）"

    hachiman "（ドッキドキ☆でワックワク♪ムフッ……な展開もあったりしちゃったりして！？ これから私、どうなっちゃうの〜！？）"

    window auto hide
    stop music fadeout 1.0
    scene black
    with Dissolve(0.5)
    pause 0.8
    scene white
    with Dissolve(1.0)
    pause 1.6
    return
