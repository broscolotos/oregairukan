label ch01_yukino_05:
    window auto hide
    play music "audio/bgm/bgm17_unusually_lively_loop.ogg"
    scene bg theme_park_street day
    show yukino coat mid_right pout at kan_ch01_stand(552) zorder 3
    show yui coat mid_center happy at kan_ch01_stand(1368) zorder 2
    with dissolve
    show head yukino coat face_right pout
    voice "audio/voice/01/YUK/05/YUK/yuk000.ogg"
    yukino "「……そろそろスプライトマウンテンの時間ね」"

    show yui coat mid_right surprised
    with dissolve
    show head yui coat face_right surprised
    voice "audio/voice/01/YUK/05/YUI/yui000.ogg"
    yui "「あ、本当だ！ 急がないと！」"

    play sound "audio/sfx/steps/se00_01_running_away_2.ogg"
    hide yui
    with dissolve
    show head yukino coat face_right pout
    voice "audio/voice/01/YUK/05/YUK/yuk001.ogg"
    yukino "「そんなに慌てなくても大丈夫よ、由比ヶ浜さん。ここからなら、歩いて行っても間に合うはずだから……もう少しゆっくりでも……」"

    hide head
    hachiman "（ん？ なんか雪ノ下、いつもより……）"

    show head yui coat face_right happy
    voice "audio/voice/01/YUK/05/YUI/yui001.ogg"
    yui "「ヒッキー！ 早く早くー！」"

    show yukino coat mid_right stare at kan_ch01_stand(960)
    with dissolve
    show head yukino coat face_right stare
    voice "audio/voice/01/YUK/05/YUK/yuk002.ogg"
    yukino "「……比企谷くん、何してるの？ 乗り遅れるわよ」"

    hide head
    hachiman "（……やっぱりな）"

    "生来の体力のなさか、それともこれまでに乗ったアトラクションのせいか、はたまた人酔いか……。いずれにせよ、雪ノ下が不調なのは明白だ。"

    voice "audio/voice/01/YUK/05/HA/ha000.ogg"
    hachiman "「……なぁ、雪ノ下」"

    show head yukino coat face_right stare
    voice "audio/voice/01/YUK/05/YUK/yuk003.ogg"
    yukino "「何？」"

    hide head
    voice "audio/voice/01/YUK/05/HA/ha001.ogg"
    hachiman "「スプライトマウンテン、もうちょっと時間あるならどっかで休んでいいか」"

    show yukino coat mid_right frown
    with dissolve
    show head yukino coat face_right frown
    voice "audio/voice/01/YUK/05/YUK/yuk004.ogg"
    yukino "「え、ええ。少しくらいは余裕があると思うけれど……」"

    show yukino coat mid_right frown at kan_ch01_stand(552)
    show yui coat mid_center pout at kan_ch01_stand(1368) zorder 2
    with dissolve
    show head yui coat face_center pout
    voice "audio/voice/01/YUK/05/YUI/yui002.ogg"
    yui "「ヒッキー、だいじょうぶ？ 疲れた？」"

    hide head
    voice "audio/voice/01/YUK/05/HA/ha002.ogg"
    hachiman "「ああ、どっと疲れが出てきた。まぁだいたいいつも一生疲れてるんだが」"

    show yui coat mid_center happy
    with dissolve
    show head yui coat face_center happy
    voice "audio/voice/01/YUK/05/YUI/yui003.ogg"
    yui "「なにそれ」"

    hide head
    voice "audio/voice/01/YUK/05/HA/ha003.ogg"
    hachiman "「まぁ、ここらでちょっと休憩しようぜ。疲れ溜めたまま歩き回るより、1回休んだ方がその後、効率的に動ける」"

    show head yui coat face_center happy
    $ kan_face_at(8.8, "yui mid_left")
    voice "audio/voice/01/YUK/05/YUI/yui004.ogg"
    show yui speaking
    yui "「はえ〜、それっぽい。確かにそんな気もするね。あ、じゃあどっかベンチ探そっか。ゆきのんもいい？」"
    show yui -speaking

    show head yukino coat face_right frown
    voice "audio/voice/01/YUK/05/YUK/yuk005.ogg"
    yukino "「ええ、構わないけれど……」"

    play sound "audio/sfx/steps/se00_29_step_2.ogg"
    window auto hide
    scene black
    with wipe_left_soft
    pause 0.4
    scene bg sky day
    with wipe_left_soft
    hide head
    "ほどなくして、手近なところにベンチを見つけ、俺は早速座らせてもらうことにした。"

    voice "audio/voice/01/YUK/05/HA/ha004.ogg"
    hachiman "「さすがに朝から歩き通しだと疲れるな……。並んでる間、立ちっぱなしだし……。悪いが、ちょっと座らせてもらおうかのう……。よっこいしょっと……」"

    show head yui coat face_right unimpressed
    voice "audio/voice/01/YUK/05/YUI/yui005.ogg"
    yui "「急におじいちゃん……。じゃ、あたしも座ろうかな。ほら、ゆきのんも。早く早く、となりとなり！」"

    show head yukino coat face_center unimpressed
    voice "audio/voice/01/YUK/05/YUK/yuk006.ogg"
    yukino "「はぁ……」"

    hide head
    "由比ヶ浜が手招くと、雪ノ下も渋々ながら隣に腰かける。"

    window auto hide
    pause 1.2
    scene bg theme_park_terrace day
    show yukino coat near_right stare at kan_ch01_stand(426) zorder 3
    show yui coat near_left happy at kan_ch01_stand(1494) zorder 2
    with dissolve
    show head yukino coat face_right stare
    voice "audio/voice/01/YUK/05/YUK/yuk007.ogg"
    yukino "「ねぇ、比企谷くん。もし、私に気を遣って休憩しているのなら……」"

    hide head
    voice "audio/voice/01/YUK/05/HA/ha005.ogg"
    hachiman "「あー、違う違う。あれだ。むしろ休憩スポットも取材すべきだろ」"

    voice "audio/voice/01/YUK/05/HA/ha006a.ogg"
    hachiman "「商工会議所なんておじいちゃんおばあちゃんしかいねぇんだから。孫と一緒に来た時のための、おすすめ休憩スポットとかめちゃくちゃ需要あるだろ」"

    voice "audio/voice/01/YUK/05/HA/ha006b.ogg"
    hachiman "「だから、こういうところも取材しようと思ってな」"

    show yukino coat near_center unimpressed
    with dissolve
    show head yukino coat face_center unimpressed
    voice "audio/voice/01/YUK/05/YUK/yuk008.ogg"
    yukino "「さっきと言ってる理由が違うじゃない。ほんと適当な人」"

    hide head
    voice "audio/voice/01/YUK/05/HA/ha007.ogg"
    hachiman "「なんでもいいから、ちょっと休もうぜ」"

    show head yui coat face_left happy
    voice "audio/voice/01/YUK/05/YUI/yui006.ogg"
    yui "「そうそう。はい、ゆきのん。さっき買ったお茶」"

    show yukino coat near_right pout
    with dissolve
    show head yukino coat face_right pout
    voice "audio/voice/01/YUK/05/YUK/yuk009.ogg"
    yukino "「あ、ありがとう……」"

    show yui coat near_left sad
    with dissolve
    show head yui coat face_left sad
    voice "audio/voice/01/YUK/05/YUI/yui007.ogg"
    yui "「ごめんね？ あたし、楽しくてちょっとはしゃぎすぎたかも。もうちょっとのんびり行っても良かったね」"

    show yukino coat near_right blush
    with dissolve
    show head yukino coat face_right blush
    voice "audio/voice/01/YUK/05/YUK/yuk010.ogg"
    yukino "「由比ヶ浜さんまで……心配しすぎよ」"

    hide head
    "雪ノ下は照れくさそうにぶつぶつ言っていたが、お茶を飲んで人心地つくと、勝気さを取り戻して切り出す。"

    show yukino coat near_right stare
    with dissolve
    show head yukino coat face_right stare
    voice "audio/voice/01/YUK/05/YUK/yuk011.ogg"
    yukino "「では、こうしましょうか」"

    voice "audio/voice/01/YUK/05/YUK/yuk012.ogg"
    yukino "「私はここで休憩スポットの取材をする。あなたたちはスプライトマウンテンの取材に行く。なかなか効率的じゃない？」"

    hide head
    voice "audio/voice/01/YUK/05/HA/ha007a.ogg"
    hachiman "「お、おう……。な、なるほど……。一理ありそうな気がするな……」"

    show yukino coat near_center vhappy
    with dissolve
    show head yukino coat face_center vhappy
    voice "audio/voice/01/YUK/05/YUK/yuk014.ogg"
    yukino "「でしょ？」"

    hide head
    "先ほど、俺の方から効率云々と言ってしまった手前、雪ノ下の案の方が効率的だと言われてしまえば、反論はしづらい。"

    show head yui coat face_left sad
    voice "audio/voice/01/YUK/05/YUI/yui008.ogg"
    yui "「でも、それだとゆきのん乗れない……」"

    show yukino coat near_right vhappy
    with dissolve
    show head yukino coat face_right vhappy
    voice "audio/voice/01/YUK/05/YUK/yuk015.ogg"
    yukino "「いいの。私、あのアトラクションあまり得意ではないし」"

    show head yui coat face_left sad
    voice "audio/voice/01/YUK/05/YUI/yui009.ogg"
    yui "「そうなの？」"

    show yukino coat near_right pout
    with dissolve
    show head yukino coat face_right pout
    voice "audio/voice/01/YUK/05/YUK/yuk016.ogg"
    yukino "「ええ。……あれって濡れるでしょ？ その点が、あくまでその点だけがちょっとネックなのよね」"

    show yui coat near_left surprised
    with dissolve
    hide head
    voice "audio/voice/01/YUK/05/HA/ha008.ogg"
    hachiman "「お、おう……」"

    hachiman "（絶叫系が怖いから、とは意地でも言わないな……）"

    show yukino coat near_right vhappy
    with dissolve
    show head yukino coat face_right vhappy
    voice "audio/voice/01/YUK/05/YUK/yuk017.ogg"
    yukino "「だから、比企谷くんと由比ヶ浜さんにお任せしてもいいかしら」"

    show yui coat near_left vhappy
    with dissolve
    show head yui coat face_left vhappy
    voice "audio/voice/01/YUK/05/YUI/yui010.ogg"
    yui "「うん、任せて！」"

    show yukino coat near_right pout
    with dissolve
    show head yukino coat face_right pout
    voice "audio/voice/01/YUK/05/YUK/yuk018.ogg"
    yukino "「では申し訳ないけれど、お言葉に甘えるわ。しばらく休んで、体調が戻ったら合流するから」"

    show yui coat near_left happy
    with dissolve
    show head yui coat face_left happy
    voice "audio/voice/01/YUK/05/YUI/yui011.ogg"
    yui "「わかった！ あたしも連絡するね」"

    hide head
    voice "audio/voice/01/YUK/05/HA/ha009.ogg"
    hachiman "「そしたらちょっと行ってくるわ。なんかあったらすぐ連絡くれ」"

    show head yukino coat face_right pout
    voice "audio/voice/01/YUK/05/YUK/yuk019.ogg"
    yukino "「ええ、悪いわね」"

    play sound "audio/sfx/steps/se00_29_step_2.ogg"
    hide yukino
    hide yui
    with dissolve
    voice "audio/voice/01/YUK/05/YUK/yuk020.ogg"
    yukino "「……比企谷くん？」"

    show yukino coat mid_right pout at kan_ch01_stand(960) zorder 3
    with dissolve
    hide head
    voice "audio/voice/01/YUK/05/HA/ha010.ogg"
    hachiman "「ん？」"

    show head yukino coat face_right pout
    voice "audio/voice/01/YUK/05/YUK/yuk021.ogg"
    yukino "「…………」"

    show yukino coat mid_left stare
    with dissolve
    show head yukino coat face_left stare
    voice "audio/voice/01/YUK/05/YUK/yuk022.ogg"
    yukino "「……いいえ、やっぱりなんでもないわ」"

    hide head
    voice "audio/voice/01/YUK/05/HA/ha011.ogg"
    hachiman "「えぇ……なに、めっちゃ気になるやつじゃんそれ……」"

    show head yukino coat face_left stare
    voice "audio/voice/01/YUK/05/YUK/yuk023.ogg"
    yukino "「……忘れてちょうだい」"

    show yukino coat mid_left stare at kan_ch01_stand(552)
    show yui coat mid_center happy at kan_ch01_stand(1368) zorder 2
    with dissolve
    show head yui coat face_center happy
    voice "audio/voice/01/YUK/05/YUI/yui012.ogg"
    yui "「それじゃゆきのん、行ってくるね！ 記事に使えそうな写真、たくさん撮ってくるから！ ゆきのんの分まで超頑張るから！」"

    show yukino coat mid_right frown
    with dissolve
    show head yukino coat face_right frown
    voice "audio/voice/01/YUK/05/YUK/yuk024.ogg"
    yukino "「……比企谷くん。由比ヶ浜さんのこと、頼んだわ」"

    hide head
    voice "audio/voice/01/YUK/05/HA/ha012.ogg"
    hachiman "「あぁ、見張っとく」"

    show yui coat mid_right frown
    with dissolve
    show head yui coat face_right frown
    voice "audio/voice/01/YUK/05/YUI/yui013.ogg"
    yui "「なんかひどい言われようだ！？」"

    show yukino coat mid_center vhappy
    with dissolve
    show head yukino coat face_center vhappy
    voice "audio/voice/01/YUK/05/YUK/yuk025.ogg"
    yukino "「ふふ、行ってらっしゃい」"

    window auto hide
    play sound "audio/sfx/steps/se00_03_walking_away_2.ogg"
    hide yui
    hide head
    with dissolve
    pause 3.2
    hide yukino
    with dissolve
    pause 0.3
    hide yui
    show yukino coat mid_right vhappy at kan_ch01_stand(960)
    with dissolve
    show head yukino coat face_right vhappy
    voice "audio/voice/01/YUK/05/YUK/yuk026.ogg"
    yukino "「……ありがとう、比企谷くん」"

    hide head
    stop music fadeout 1.0
    scene black
    with Dissolve(0.5)
    pause 3.0
    return
