label ch03_yukino_01:
    window auto hide
    play music "audio/bgm/bgm08_morning_comes_over_them_loop.ogg"
    scene bg school_entrance day
    with Dissolve(1.0)
    "季節は巡り、高校生活、最後の春が始まった。"

    window auto hide
    pause 0.6
    scene bg clubroom day
    show yukino school_uniform mid_right pout at kan_ch01_stand(960) zorder 3
    with dissolve
    show head yukino school_uniform face_right pout
    voice "audio/voice/03/YUK/01/YUK/yuk000.ogg"
    yukino "「比企谷くん、紅茶のおかわりは？」"

    hide head
    voice "audio/voice/03/YUK/01/HA/ha000.ogg"
    hachiman "「ん、ああ、悪い。もらえるか」"

    show head yukino school_uniform face_right pout
    voice "audio/voice/03/YUK/01/YUK/yuk001.ogg"
    yukino "「ええ」"

    window show
    hide yukino
    with dissolve
    play sound "audio/sfx/interactions/se01_22_tea_pour.ogg"
    pause 2.5
    play sound "audio/sfx/interactions/se01_21_cup_set_down.ogg"
    pause 1.5
    scene bg clubroom day
    show yukino school_uniform mid_left pout at kan_ch01_stand(960) zorder 3
    with dissolve
    show head yukino school_uniform face_left pout
    window auto
    voice "audio/voice/03/YUK/01/YUK/yuk002.ogg"
    yukino "「はい、どうぞ」"

    hide head
    voice "audio/voice/03/YUK/01/HA/ha001.ogg"
    hachiman "「サンキュ」"

    show head yukino school_uniform face_left pout
    voice "audio/voice/03/YUK/01/YUK/yuk003.ogg"
    yukino "「どういたしまして」"

    hide yukino
    with dissolve
    hide head
    "バレンタインフェスの実績から、奉仕部は正式に部として認可され、この部室ではいつも通りの穏やかな時間が流れている。"

    hachiman "（まぁ……変わったこともあるが……）"

    window auto hide
    pause 1.2
    scene bg clubroom day at kan_cam(1.5, 320, 113.3)
    show yui school_uniform mid_center happy at kan_ch01_stand(960) zorder 3
    show iroha school_uniform mid_center happy at kan_ch01_stand(1494) zorder 2
    show komachi sobu_uniform mid_center happy at kan_ch01_stand(426) zorder 1
    with dissolve
    show head yui school_uniform face_center happy
    voice "audio/voice/03/YUK/01/YUI/yui000.ogg"
    yui "「でさー、ショッピングモールの近くにボウリング場ができてねー」"

    show head komachi sobu_uniform face_center happy
    voice "audio/voice/03/YUK/01/KO/ko000.ogg"
    komachi "「おおっ！ それってこの前ネットで記事になってたところですよね！ 小町も気になってたんですよー！」"

    show head yui school_uniform face_center happy
    voice "audio/voice/03/YUK/01/YUI/yui001.ogg"
    yui "「そうそう！ ボウリング以外にもダーツとか卓球とかビリヤードとか、なんかいろいろできちゃうんだってー！」"

    show head iroha school_uniform face_center happy
    voice "audio/voice/03/YUK/01/IR/ir000.ogg"
    iroha "「あ、いいですねー！」"

    show head komachi sobu_uniform face_center happy
    voice "audio/voice/03/YUK/01/KO/ko001.ogg"
    komachi "「では、今度みんなで行きましょうか！」"

    show yui school_uniform mid_center vhappy
    show iroha school_uniform mid_center vhappy
    with dissolve
    show head yui school_uniform face_center vhappy
    voice "audio/voice/03/YUK/01/YUI/yui002.ogg"
    yui "「だねだね！ 行こー！」"

    show head iroha school_uniform face_center vhappy
    $ kan_face_at(1.2, "iroha mid_left happy")
    voice "audio/voice/03/YUK/01/IR/ir001.ogg"
    show iroha speaking
    iroha "「ですね！ それじゃお米ちゃん、スケジュールとかいい具合に段取っておいて」"
    show iroha -speaking

    show komachi sobu_uniform mid_center surprised
    with dissolve
    show head komachi sobu_uniform face_center surprised
    $ kan_face_at(2.0, "komachi angry")
    voice "audio/voice/03/YUK/01/KO/ko002.ogg"
    show komachi speaking
    komachi "「あ、なんかしれっと押し付けられた。あと小町の名前は小町です！」"
    show komachi -speaking

    hide head
    "春、総武高に入学した小町は、奉仕部へ加わり、2代目部長となっていた。"

    hachiman "（それにしても、小町と一色、仲良いよね……やっぱ似たとこあるからか）"

    show yui school_uniform mid_center happy
    with dissolve
    show head yui school_uniform face_center happy
    voice "audio/voice/03/YUK/01/YUI/yui003.ogg"
    yui "「ゆきのんとヒッキーも行こうね！」"

    show head yukino school_uniform face_center pout
    voice "audio/voice/03/YUK/01/YUK/yuk004.ogg"
    yukino "「えぇ、楽しそうね。お供させてもらおうかしら」"

    hide head
    voice "audio/voice/03/YUK/01/HA/ha002.ogg"
    hachiman "「前向きに検討しておく」"

    show yui school_uniform mid_center pout
    show iroha school_uniform mid_center sad
    show komachi sobu_uniform mid_center unimpressed
    with dissolve
    show head yui school_uniform face_center pout
    voice "audio/voice/03/YUK/01/YUI/yui004.ogg"
    yui "「ヒッキーのはそれ絶対に行かないやつだし！」"

    show head iroha school_uniform face_center sad
    voice "audio/voice/03/YUK/01/IR/ir002.ogg"
    iroha "「ほんと、先輩は変わらないですねー」"

    hide head
    voice "audio/voice/03/YUK/01/HA/ha003.ogg"
    hachiman "「いや、お前らで楽しんでくればいいじゃん……。だいたいボウリングって、1レーンに4人くらいまでじゃなかった？ 5人で行って俺1人が余る未来しか見えないんだけど……」"

    show yui school_uniform mid_center angry
    with dissolve
    show head yui school_uniform face_center angry
    voice "audio/voice/03/YUK/01/YUI/yui005.ogg"
    yui "「だ、大丈夫だよ！ その辺りはなんかうまいことできるよきっと！」"

    scene bg clubroom day
    show yukino school_uniform mid_right pout at kan_ch01_stand(960) zorder 3
    with dissolve
    show head yukino school_uniform face_right pout
    voice "audio/voice/03/YUK/01/YUK/yuk005.ogg"
    yukino "「ええ。私たちが1ゲーム終わったら、ちゃんとあなたにレーンを譲るわ。そしてあなたがボウリングに興じているところもちゃんと後ろで見ていてあげるから」"

    hide head
    voice "audio/voice/03/YUK/01/HA/ha004.ogg"
    hachiman "「え、なに、俺ひとりでボウリングさせるつもり？ 一緒にはやってくれないの？ 晒し者？」"

    show head yukino school_uniform face_right pout
    voice "audio/voice/03/YUK/01/YUK/yuk006.ogg"
    yukino "「ストライクを取ったら拍手もするから、携帯に連絡してちょうだい」"

    hide head
    voice "audio/voice/03/YUK/01/HA/ha005.ogg"
    hachiman "「えぇ……、なにそのリモートボウリング……。やだ今どきぃ……。後ろで見ててくれるんじゃなかったのかよ……。それもう置いてきぼり喰らってんじゃん俺……」"

    show yukino school_uniform mid_right vhappy
    with dissolve
    show head yukino school_uniform face_right vhappy
    voice "audio/voice/03/YUK/01/YUK/yuk007.ogg"
    yukino "「冗談よ。ともあれ、比企谷くんも一緒に行くということで」"

    show yukino school_uniform mid_center vhappy
    with dissolve
    show head yukino school_uniform face_center vhappy
    voice "audio/voice/03/YUK/01/YUK/yuk008.ogg"
    yukino "「ボウリング、楽しそうじゃない？」"

    hide head
    voice "audio/voice/03/YUK/01/HA/ha006.ogg"
    hachiman "「……わかったよ」"

    window auto hide
    pause 1.1
    scene bg clubroom day at kan_cam(1.5, 320, 113.3)
    show yui school_uniform mid_center vhappy at kan_ch01_stand(960) zorder 3
    show iroha school_uniform mid_center happy at kan_ch01_stand(1494) zorder 2
    show komachi sobu_uniform mid_center surprised at kan_ch01_stand(426) zorder 1
    with dissolve
    show head komachi sobu_uniform face_center surprised
    voice "audio/voice/03/YUK/01/KO/ko003.ogg"
    komachi "「おぉ」"

    show head iroha school_uniform face_center happy
    voice "audio/voice/03/YUK/01/IR/ir003.ogg"
    iroha "「へえ」"

    show head yui school_uniform face_center vhappy
    voice "audio/voice/03/YUK/01/YUI/yui006.ogg"
    yui "「ふふっ」"

    hide head
    voice "audio/voice/03/YUK/01/HA/ha007.ogg"
    hachiman "「……なに？」"

    show komachi sobu_uniform mid_center happy
    with dissolve
    show head komachi sobu_uniform face_center happy
    voice "audio/voice/03/YUK/01/KO/ko004.ogg"
    komachi "「いや、あの屁理屈ごね野郎のお兄ちゃんが、素直に折れるなぁと思って」"

    show head iroha school_uniform face_center happy
    voice "audio/voice/03/YUK/01/IR/ir004.ogg"
    iroha "「へー。雪乃先輩、めっちゃ尻に敷くタイプなんですね」"

    show head yukino school_uniform face_center avoid
    voice "audio/voice/03/YUK/01/YUK/yuk009.ogg"
    yukino "「べ、別にそういうわけでは……」"

    hide head
    voice "audio/voice/03/YUK/01/HA/ha008.ogg"
    hachiman "「そうだ。ただ俺が大人になっただけだ」"

    show head yukino school_uniform face_right stare
    voice "audio/voice/03/YUK/01/YUK/yuk010.ogg"
    yukino "「ええ。目上の相手には逆らわないということを、彼は学んだだけよ」"

    scene bg clubroom day
    show yukino school_uniform mid_right stare at kan_ch01_stand(960) zorder 3
    with dissolve
    hide head
    voice "audio/voice/03/YUK/01/HA/ha009.ogg"
    hachiman "「大人ってそういう意味じゃないんだよなぁ……」"

    show head yui school_uniform face_right vhappy
    voice "audio/voice/03/YUK/01/YUI/yui007.ogg"
    yui "「ふふっ、あはは！ 仲良しでいいね！」"

    show yukino school_uniform mid_center blush
    with dissolve
    hide head
    voice "audio/voice/03/YUK/01/MX/mx000.ogg"
    "ふたり" "「…………」\n「…………」"

    window auto hide
    pause 1.1
    scene bg clubroom day at kan_cam(1.5, 320, 113.3)
    show yui school_uniform mid_center vhappy at kan_ch01_stand(960) zorder 3
    show iroha school_uniform mid_right sad at kan_ch01_stand(1494) zorder 2
    show komachi sobu_uniform mid_left sad at kan_ch01_stand(426) zorder 1
    with dissolve
    show head iroha school_uniform face_right sad
    voice "audio/voice/03/YUK/01/IR/ir005.ogg"
    iroha "「……いや、今さら照れられても。はー、出たよ、クソみたいなイチャつき」"

    show yui school_uniform mid_right pout
    with dissolve
    show head yukino school_uniform face_right blush
    voice "audio/voice/03/YUK/01/YUK/yuk012.ogg"
    yukino "「イ、イチャって……」"

    show head komachi sobu_uniform face_left sad
    voice "audio/voice/03/YUK/01/KO/ko005.ogg"
    komachi "「う〜ん……。仲が良いに越したことはないですけど、妹としては、兄がイチャこいてる姿を見るのはキツいものがありますね……」"

    show yui school_uniform mid_left sad
    with dissolve
    hide head
    voice "audio/voice/03/YUK/01/HA/ha011.ogg"
    hachiman "「キツいて……」"

    hachiman "（妹に見られるお兄ちゃんのほうがキツいのよ？）"

    show yui school_uniform mid_center angry
    with dissolve
    show head yui school_uniform face_center angry
    voice "audio/voice/03/YUK/01/YUI/yui008.ogg"
    yui "「あ、あたしは全然そんな風に思ってないよ！」"

    show head yukino school_uniform face_right pout
    voice "audio/voice/03/YUK/01/YUK/yuk013.ogg"
    yukino "「そ、そうよね」"

    show yui school_uniform mid_center happy
    with dissolve
    show head yui school_uniform face_center happy
    voice "audio/voice/03/YUK/01/YUI/yui009.ogg"
    yui "「うん！」"

    window auto hide
    pause 0.5
    scene bg clubroom day
    show yukino school_uniform mid_right pout at kan_ch01_stand(552) zorder 3
    show yui school_uniform mid_center happy at kan_ch01_stand(1368) zorder 2
    with dissolve
    voice "audio/voice/03/YUK/01/YUI/yui010.ogg"
    yui "「むしろあたしは、もっともっとふたりがラブラブなところが見たい！」"

    show yukino school_uniform mid_right blush
    with dissolve
    hide head
    voice "audio/voice/03/YUK/01/HA/ha012.ogg"
    hachiman "「えぇ……なにそれ……ていうか死語にもほどがあるだろ……」"

    show head yukino school_uniform face_right blush
    voice "audio/voice/03/YUK/01/YUK/yuk014.ogg"
    yukino "「ラブ、ラブ……？」"

    show yui school_uniform mid_center vhappy
    with dissolve
    show head yui school_uniform face_center vhappy
    voice "audio/voice/03/YUK/01/YUI/yui011.ogg"
    yui "「うん！ だってふたりがラブラブだとさ、なんかあたしも嬉しいっていうか楽しいっていうか……」"

    voice "audio/voice/03/YUK/01/YUI/yui012.ogg"
    yui "「だからボウリングも楽しみだなー！ そういう場面、たくさん見れそう！」"

    show yukino school_uniform mid_center avoid
    with dissolve
    show head yukino school_uniform face_center avoid
    voice "audio/voice/03/YUK/01/YUK/yuk015.ogg"
    yukino "「……な、なんだか急に、ボウリングへ行くのが恥ずかしくなってきたわ……」"

    hide head
    voice "audio/voice/03/YUK/01/HA/ha013.ogg"
    hachiman "「どうする？ やめる？ その日風邪引く？」"

    show yui school_uniform mid_center surprised
    with dissolve
    show head yui school_uniform face_center surprised
    voice "audio/voice/03/YUK/01/YUI/yui013.ogg"
    yui "「えー！？ なんでなんで！？ 行こうよー！」"

    show head iroha school_uniform face_center worried
    voice "audio/voice/03/YUK/01/IR/ir006.ogg"
    iroha "「……すごいなぁこの3人。なんでこんな、変わらずにいられんの？」"

    show head komachi sobu_uniform face_center vhappy
    voice "audio/voice/03/YUK/01/KO/ko006.ogg"
    komachi "「そりゃまぁ、《本物》ですからね」"

    scene bg school_entrance day
    with dissolve
    hide head
    "——季節は巡り、春。"

    "奉仕部の日常は去年よりも賑やかになりながらも、穏やかな時間が流れていくのだった。"

    stop music fadeout 1.0
    scene black
    with Dissolve(0.5)
    pause 1.9
    return
