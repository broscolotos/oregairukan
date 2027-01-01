label ch01_yukino_06:
    window auto hide
    play ambient "audio/sfx/steps/se00_18l_walking_long_1_ringing_loop.ogg" loop
    play music "audio/bgm/bgm09_their_everyday_never_changes_loop.ogg"
    scene bg sky day
    with dissolve
    "スプライトマウンテンに向かう途中、由比ヶ浜が呟いた。"

    show head yui coat face_center sad
    voice "audio/voice/01/YUK/06/YUI/yui000.ogg"
    yui "「ゆきのん、大丈夫かなぁ……」"

    hide head
    voice "audio/voice/01/YUK/06/HA/ha000.ogg"
    hachiman "「わからんが……。まぁ、少し休めば大丈夫だろ」"

    show head yui coat face_center sad
    voice "audio/voice/01/YUK/06/YUI/yui001.ogg"
    yui "「うん、だといいな……」"

    stop ambient fadeout 0.5
    window auto hide
    pause 0.8
    scene bg theme_park_street day
    show yui coat mid_center angry at kan_ch01_stand(960) zorder 3
    with dissolve
    show head yui coat face_center angry
    voice "audio/voice/01/YUK/06/YUI/yui002.ogg"
    yui "「っていうかヒッキー、ゆきのんが調子悪いのよく気付いたね」"

    hide head
    voice "audio/voice/01/YUK/06/HA/ha001.ogg"
    hachiman "「まぁ……前回のことがあったからな。あと、声の張りがなかったし、足元もふらついてた」"

    show yui coat mid_center happy
    with dissolve
    show head yui coat face_center happy
    voice "audio/voice/01/YUK/06/YUI/yui003.ogg"
    yui "「……ヒッキーって、ゆきのんのこと、よく見てるよね」"

    hide head
    voice "audio/voice/01/YUK/06/HA/ha002.ogg"
    hachiman "「いや別に全然。よくは見てない」"

    show head yui coat face_center happy
    voice "audio/voice/01/YUK/06/YUI/yui004.ogg"
    yui "「そんなことないよ。めっちゃ見てると思う」"

    hide head
    voice "audio/voice/01/YUK/06/HA/ha003.ogg"
    hachiman "「えぇ……。なに、見すぎってこと？ 俺、気持ち悪い奴じゃん……」"

    show yui coat mid_center surprised
    with dissolve
    show head yui coat face_center surprised
    $ kan_face_at(1.7, "yui happy")
    voice "audio/voice/01/YUK/06/YUI/yui005.ogg"
    show yui speaking
    yui "「そ、そうじゃなくて！ なんてーの？ 気にしてるって言うか、気にかけてるって言うか……」"
    show yui -speaking

    hide head
    voice "audio/voice/01/YUK/06/HA/ha004.ogg"
    hachiman "「……ああ。まぁ、雪ノ下が張り切ってる時はなにかと不安だからな……。お前も覚えがあるだろ」"

    show yui coat mid_center pout
    with dissolve
    show head yui coat face_center pout
    voice "audio/voice/01/YUK/06/YUI/yui006.ogg"
    yui "「あー、うん。頑張りすぎちゃうからね……」"

    hide head
    voice "audio/voice/01/YUK/06/HA/ha005.ogg"
    hachiman "「だろ？」"

    show yui coat mid_center happy
    with dissolve
    show head yui coat face_center happy
    $ kan_face_at(1.7, "yui angry")
    voice "audio/voice/01/YUK/06/YUI/yui007.ogg"
    show yui speaking
    yui "「うん。……けど、それだけじゃない気がする」"
    show yui -speaking

    hide head
    voice "audio/voice/01/YUK/06/HA/ha006.ogg"
    hachiman "「……ん？ なにどういうこと？」"

    show yui coat mid_center happy
    with dissolve
    show head yui coat face_center happy
    voice "audio/voice/01/YUK/06/YUI/yui008.ogg"
    yui "「あ、なんでもない！ なんでもない！」"

    voice "audio/voice/01/YUK/06/YUI/yui009.ogg"
    yui "「ていうかあれだね！ ゆきのんの分も、取材頑張んないとね！」"

    hide head
    voice "audio/voice/01/YUK/06/HA/ha007.ogg"
    hachiman "「だな。下手な取材してきたらあとで雪ノ下にダメ出しされてしまう……」"

    show yui coat mid_center pout
    with dissolve
    show head yui coat face_center pout
    voice "audio/voice/01/YUK/06/YUI/yui010.ogg"
    yui "「そうかなぁ……。ダメ出しはしないんじゃない？」"

    hide head
    voice "audio/voice/01/YUK/06/HA/ha008.ogg"
    hachiman "「そうかぁ？」"

    show yui coat mid_center happy
    with dissolve
    show head yui coat face_center happy
    voice "audio/voice/01/YUK/06/YUI/yui011.ogg"
    yui "「うん。ゆきのんなら……」"

    show yui coat mid_left angry
    with dissolve
    show head yui coat face_left angry
    voice "audio/voice/01/YUK/06/YUI/yui012.ogg"
    yui "「気にする必要はないわ。比企谷くんに任せたらこうなることはわかっていたもの。では、改めて一緒に取材、行きましょうか」"

    show yui coat mid_center happy
    with dissolve
    show head yui coat face_center happy
    voice "audio/voice/01/YUK/06/YUI/yui013.ogg"
    yui "「みたいな？」"

    hide head
    voice "audio/voice/01/YUK/06/HA/ha009.ogg"
    hachiman "「やだなにそのモノマネ似てる。ていうかマジで言いそうだな」"

    show head yui coat face_center happy
    voice "audio/voice/01/YUK/06/YUI/yui014.ogg"
    yui "「でしょ？」"

    hide head
    voice "audio/voice/01/YUK/06/HA/ha010.ogg"
    hachiman "「ああ。まぁ、取材し直して負担かけるのもなんだ。しっかり取材頑張りますか」"

    show yui coat mid_center vhappy
    with dissolve
    show head yui coat face_center vhappy
    voice "audio/voice/01/YUK/06/YUI/yui015.ogg"
    yui "「……うんっ！」"

    hide head
    voice "audio/voice/01/YUK/06/HA/ha011.ogg"
    hachiman "「んじゃま、まずはスプライトマウンテンの正面からの写真を……」"

    play sound "audio/sfx/tech/se03_300_camera_shutter.ogg"
    show head yui coat face_center vhappy
    voice "audio/voice/01/YUK/06/YUI/yui016.ogg"
    yui "「撮れた？」"

    hide head
    voice "audio/voice/01/YUK/06/HA/ha012.ogg"
    hachiman "「あぁ、バッチリだ」"

    show yui coat mid_right vhappy
    with dissolve
    show head yui coat face_right vhappy
    voice "audio/voice/01/YUK/06/YUI/yui017.ogg"
    yui "「じゃあこの調子でどんどん写真を撮ってこう！」"

    window auto hide
    pause 0.6
    scene bg sky day
    with dissolve
    voice "audio/voice/01/YUK/06/YUI/yui018.ogg"
    yui "「わぁっ！ すごいすごい！ 『いたちどんとフェレットどん』の衣装がバレンタインっぽくなってる！」"

    show head yui coat face_right happy
    voice "audio/voice/01/YUK/06/YUI/yui019.ogg"
    yui "「ヒッキー、写真撮って写真！」"

    hide head
    voice "audio/voice/01/YUK/06/HA/ha013.ogg"
    hachiman "「おう」"

    play sound "audio/sfx/tech/se03_300_camera_shutter.ogg"
    show head yui coat face_left happy
    voice "audio/voice/01/YUK/06/YUI/yui020.ogg"
    yui "「あっ、あっちも！ みんなチョコ持ってる！ 可愛い〜！」"

    hide head
    voice "audio/voice/01/YUK/06/HA/ha014.ogg"
    hachiman "「はいよ」"

    play sound "audio/sfx/tech/se03_300_camera_shutter.ogg"
    show head yui coat face_center happy
    voice "audio/voice/01/YUK/06/YUI/yui021.ogg"
    yui "「あとは……きゃっ！」"

    play sound "audio/sfx/interactions/se01_13_chair_sit.ogg"
    window auto hide
    pause 1.0
    scene bg theme_park_street day
    show yui coat near_center surprised at kan_ch01_stand(960) zorder 3
    with dissolve
    hide head
    voice "audio/voice/01/YUK/06/HA/ha015.ogg"
    hachiman "「おっと。大丈夫か」"

    show yui coat near_center blush
    with dissolve
    show head yui coat face_center blush
    voice "audio/voice/01/YUK/06/YUI/yui022.ogg"
    yui "「あ……ご、ごめんね」"

    hide head
    voice "audio/voice/01/YUK/06/HA/ha016.ogg"
    hachiman "「いや。それより、はしゃぎすぎて転ばないようにな」"

    show yui coat near_center happy
    with dissolve
    show head yui coat face_center happy
    voice "audio/voice/01/YUK/06/YUI/yui023.ogg"
    yui "「はーい……ヒッキー、なんかパパみたい」"

    hide head
    voice "audio/voice/01/YUK/06/HA/ha017.ogg"
    hachiman "「ははは、俺にパパ活しても、金はまったく払えないぞ」"

    show yui coat near_center annoyed
    with dissolve
    show head yui coat face_center annoyed
    voice "audio/voice/01/YUK/06/YUI/yui024.ogg"
    yui "「そんなのする気ないから！」"

    hide head
    voice "audio/voice/01/YUK/06/HA/ha018.ogg"
    hachiman "「むしろ、俺がパパ活するまである。俺を養ってくれる人探さねえと……」"

    show yui coat near_center unimpressed
    with dissolve
    show head yui coat face_center unimpressed
    voice "audio/voice/01/YUK/06/YUI/yui025.ogg"
    yui "「また変なこと言ってる……」"

    play ambient "audio/sfx/large-group/se05_07l_park_crowd_loop.ogg" loop
    show yui coat mid_center happy
    with dissolve
    show head yui coat face_center happy
    voice "audio/voice/01/YUK/06/YUI/yui026.ogg"
    yui "「それにしても、お客さんいっぱいだね」"

    hide head
    voice "audio/voice/01/YUK/06/HA/ha019.ogg"
    hachiman "「イベント効果は抜群だなぁ。はぐれないように気をつけてくれ。俺はただでさえはぐれやすいんだ」"

    show yui coat mid_center vhappy
    with dissolve
    show head yui coat face_center vhappy
    voice "audio/voice/01/YUK/06/YUI/yui027.ogg"
    yui "「あはは、なにそれ」"

    stop ambient
    stop music fadeout 0.4
    play sound "audio/sfx/interactions/se01_12_item_hand_over.ogg"
    show yui coat near_center angry
    with dissolve
    hide head
    "不意に、袖口を引かれる。"

    "見れば由比ヶ浜が、控えめに俺の袖をつまんでいた。"

    play music "audio/bgm/bgm61_whoever_has_fun_wins_loop.ogg"
    voice "audio/voice/01/YUK/06/HA/ha020.ogg"
    hachiman "「……お？ え、ちょ、なに」"

    show head yui coat face_center angry
    voice "audio/voice/01/YUK/06/YUI/yui028.ogg"
    yui "「はぐれないようにって言ったの、ヒッキーじゃん」"

    hide head
    voice "audio/voice/01/YUK/06/HA/ha021.ogg"
    hachiman "「いや、それはそうなんだが……別にそこまでしなくても……」"

    show head yui coat face_center angry
    $ kan_face_at(2.8, "yui blush")
    voice "audio/voice/01/YUK/06/YUI/yui029.ogg"
    show yui speaking
    yui "「い、いいの、これで！ 手を繋ぐのは、さすがに恥ずかしいし……」"
    show yui -speaking

    hide head
    hachiman "（確かに、緊張しすぎて取材どころじゃなくなるな……。でもこうして袖を掴まれるのも落ち着かないんだけど……）"

    voice "audio/voice/01/YUK/06/HA/ha022.ogg"
    hachiman "「あの、お互い離れないように気をつけるじゃダメ？」"

    show head yui coat face_center blush
    voice "audio/voice/01/YUK/06/YUI/yui030.ogg"
    show yui speaking
    yui "「……ダメ」"
    show yui -speaking

    hide head
    hachiman "（ダメかー）"

    voice "audio/voice/01/YUK/06/HA/ha023.ogg"
    hachiman "「……じゃあ、まぁ、お好きにどうぞ」"

    show yui coat near_center vhappy
    with dissolve
    show head yui coat face_center vhappy
    voice "audio/voice/01/YUK/06/YUI/yui031.ogg"
    yui "「っ、うん！ 好きにする！」"

    show yui coat near_right vhappy
    with dissolve
    show head yui coat face_right vhappy
    voice "audio/voice/01/YUK/06/YUI/yui032.ogg"
    yui "「あ、ヒッキー！ あそこの写真も撮って！」"

    hide head
    voice "audio/voice/01/YUK/06/HA/ha024.ogg"
    hachiman "「お、おう」"

    play sound "audio/sfx/tech/se03_300_camera_shutter.ogg"
    hachiman "（袖を掴まれてると、思った以上に動きづらいな……）"

    show yui coat near_center vhappy
    with dissolve
    show head yui coat face_center vhappy
    voice "audio/voice/01/YUK/06/YUI/yui033.ogg"
    yui "「ヒッキーヒッキー！ 今度はあれ！」"

    hide head
    voice "audio/voice/01/YUK/06/HA/ha025.ogg"
    hachiman "「ん」"

    play sound "audio/sfx/tech/se03_300_camera_shutter.ogg"
    hachiman "（ちょっと？ ガハマさん？ くいくいって引っ張るのやめてくださらない？ なんかすっごく恥ずかしいんだけど……！）"

    show yui coat near_center happy
    with dissolve
    show head yui coat face_center happy
    voice "audio/voice/01/YUK/06/YUI/yui034.ogg"
    yui "「ヒッキー、次はあっちのほう行ってみよう！」"

    hide head
    voice "audio/voice/01/YUK/06/HA/ha026.ogg"
    hachiman "「はいはい……」"

    scene black
    with Dissolve(0.5)
    pause 1.0
    scene bg theme_park_street day
    with Dissolve(0.5)
    voice "audio/voice/01/YUK/06/HA/ha027.ogg"
    hachiman "「……よし、周辺の写真はこれで大体撮り終えたか」"

    show yui coat near_center happy at kan_ch01_stand(960) zorder 3
    with dissolve
    show head yui coat face_center happy
    voice "audio/voice/01/YUK/06/YUI/yui035.ogg"
    yui "「だね。じゃあそろそろ中に入ろっか。えっと待ち時間は……」"

    show yui coat near_right surprised
    with dissolve
    show head yui coat face_right surprised
    voice "audio/voice/01/YUK/06/YUI/yui036.ogg"
    yui "「ってやば！？ これすぐ行けるじゃん！ 急ごっ、ヒッキー！」"

    hide head
    voice "audio/voice/01/YUK/06/HA/ha028.ogg"
    hachiman "「なにっ！？ ちょっと？ そんな引っ張んないで？ この袖、ワンちゃんのリードじゃないのよー？」"

    show head yui coat face_right surprised
    voice "audio/voice/01/YUK/06/YUI/yui037.ogg"
    yui "「いいから！ ほら、早く早く！」"

    window auto hide
    play sound "audio/sfx/steps/se00_09_group_running_away_2.ogg"
    stop music fadeout 0.4
    scene black
    with wipe_right_soft
    pause 1.8
    play music "audio/bgm/bgm56_yui_reads_the_room_loop.ogg"
    scene ev yui_ride a
    with ImageDissolve(im.Scale("images/mask/oval.webp", 1920, 1080), 0.6, 32)
    hide head
    "ライドがゆっくりと動き出すと、ファンシーな音楽が流れ出す。"

    voice "audio/voice/01/YUK/06/YUI/yui038.ogg"
    yui "「あっ！ 見てみて、ヒッキー！ アトラクションの中のみんなもバレンタインっぽい服に変わってる！」"

    voice "audio/voice/01/YUK/06/HA/ha029a.ogg"
    hachiman "「バレンタインっぽい服ってなんだよ……。マリーンズのユニフォーム？ めっちゃ適当なこと言ってんじゃんこいつ……」"

    voice "audio/voice/01/YUK/06/HA/ha030.ogg"
    hachiman "「いやまぁ確かに仕様は変わってるっぽいから、記事に起こしやすくて助かるけど……」"

    voice "audio/voice/01/YUK/06/YUI/yui039.ogg"
    yui "「ね。けどカメラの持ち込み禁止なのが、ちょっと残念。ゆきのんにも見せてあげたかったなぁ……」"

    voice "audio/voice/01/YUK/06/HA/ha031.ogg"
    hachiman "「まぁ、落としたら大変だからな。こればっかりはしょうがない」"

    voice "audio/voice/01/YUK/06/YUI/yui040.ogg"
    yui "「だねぇ……」"

    hachiman "（それにしても……ガハマさんてば、なんか近くないですか？ さっきから柔らかい二の腕が当たってるんですけど？）"

    hachiman "（身動ぎする度にくっついては離れてむず痒いし、シャンプーだか香水だかの甘い香りが漂ってくるしで、すっごく気が散る……）"

    voice "audio/voice/01/YUK/06/YUI/yui041.ogg"
    yui "「ヒッキー、どしたの。なんかそわそわしてない？ こういうアトラクション苦手？」"

    voice "audio/voice/01/YUK/06/HA/ha032.ogg"
    hachiman "「……いや、問題ない。大丈夫だ」"

    voice "audio/voice/01/YUK/06/YUI/yui042.ogg"
    yui "「そ？ ならいいけど」"

    window auto hide
    pause 0.3
    scene ev yui_ride b at kan_cam(1.7, 332, 294)
    with dissolve
    voice "audio/voice/01/YUK/06/YUI/yui043.ogg"
    yui "「……あ！ 見てみて！ あれ可愛いー！」"

    play sound "audio/sfx/random/se10_327_mascot_squeak.ogg"
    "可愛いキャラを見つけたようで、由比ヶ浜は夢中になって身を乗り出す。"

    "ただそれが、俺側にいるキャラだったので、俺の懐に由比ヶ浜が潜り込んでくるような形となった。"

    "由比ヶ浜の肩口がぴたりと俺の胸に密着し、ほっそりとした手のひらが、俺の太ももに置かれている。"

    hachiman "（近い近い近いっ！ あと手置いてる場所！ いろいろとマズい！）"

    window auto hide
    scene ev yui_ride a
    with dissolve
    scene ev yui_ride b
    with dissolve
    voice "audio/voice/01/YUK/06/YUI/yui044.ogg"
    yui "「……あー、見えなくなっちゃった。さっきの子可愛かったー。あの子見るためにもう1回乗ってもいいくらい」"

    scene ev yui_ride a
    with dissolve
    hachiman "（ふぅ……やっと離れてくれた）"

    hachiman "（いやいや、なんでこいつはこんなに無防備なの？）"

    hachiman "（……てか）"

    voice "audio/voice/01/YUK/06/HA/ha033.ogg"
    hachiman "「……由比ヶ浜、手」"

    voice "audio/voice/01/YUK/06/YUI/yui045.ogg"
    yui "「へ？」"

    hachiman "（あなたのお手々だけ、まーだ俺の太ももに残されてるんですけど？）"

    scene ev yui_ride c
    with dissolve
    voice "audio/voice/01/YUK/06/YUI/yui046.ogg"
    yui "「あっ！ ごめんごめん！」"

    voice "audio/voice/01/YUK/06/HA/ha034.ogg"
    hachiman "「や、別に……」"

    voice "audio/voice/01/YUK/06/YUI/yui047.ogg"
    yui "「…………」"

    voice "audio/voice/01/YUK/06/HA/ha035.ogg"
    hachiman "「……あっ」"

    voice "audio/voice/01/YUK/06/YUI/yui048.ogg"
    yui "「ひゃ！？ な、何？」"

    voice "audio/voice/01/YUK/06/HA/ha036.ogg"
    hachiman "「いや、そろそろだぞ」"

    stop music fadeout 0.4
    voice "audio/voice/01/YUK/06/YUI/yui049.ogg"
    yui "「え？ あ、わわっ！？」"

    play sound "audio/sfx/atmospheric/se02_01_roller_coaster_rumble.ogg"
    play sound "audio/sfx/atmospheric/se02_300_roller_coaster_clank.ogg"
    window auto hide
    scene white
    with ImageDissolve(im.Scale("images/mask/clouds.webp", 1920, 1080), 0.3, 16)
    scene black
    with Dissolve(0.3)
    show head yui home face_center surprised
    voice "audio/voice/01/YUK/06/YUI/yui050.ogg"
    yui "「ひゃあぁあああっ！？」"

    play sound "audio/sfx/random/se10_319_ride_stop_brakes.ogg"
    window auto hide
    scene white
    with ImageDissolve(im.Scale("images/mask/burst_dark_x.webp", 1920, 1080), 0.4, 16)
    scene bg sky evening
    with ImageDissolve(im.Scale("images/mask/gradient_vertical.webp", 1920, 1080), 0.4, 64)
    pause 0.4
    scene black
    with Dissolve(0.5)
    pause 0.8
    play music "audio/bgm/bgm41_peaceful_days_are_precious_loop.ogg"
    scene bg theme_park_street evening
    show yui coat mid_center vhappy at kan_ch01_stand(960) zorder 3
    with Dissolve(0.5)
    show head yui coat face_center vhappy
    voice "audio/voice/01/YUK/06/YUI/yui051.ogg"
    yui "「やー、楽しかったね。スプライトマウンテン！」"

    hide head
    voice "audio/voice/01/YUK/06/HA/ha037.ogg"
    hachiman "「……そうだな」"

    hachiman "（こっちはドキドキしすぎて、楽しいと感じる余裕すらなかった……）"

    show yui coat mid_center happy
    with dissolve
    show head yui coat face_center happy
    voice "audio/voice/01/YUK/06/YUI/yui052.ogg"
    yui "「次どうしようか？」"

    hide head
    voice "audio/voice/01/YUK/06/HA/ha038.ogg"
    hachiman "「とりあえず雪ノ下に連絡だな」"

    show head yui coat face_center happy
    voice "audio/voice/01/YUK/06/YUI/yui053.ogg"
    yui "「あ、うん。だね。今送る……」"

    hide head
    voice "audio/voice/01/YUK/06/HA/ha039.ogg"
    hachiman "「おお、頼む。そしたら、返事待ちつつ、ぶらぶらと来たほう戻るか……。ついでに、適当に写真撮って……。あ、パレードとかも一緒に撮ったほうがいいか」"

    show yui coat mid_right vhappy
    with dissolve
    show head yui coat face_right vhappy
    voice "audio/voice/01/YUK/06/YUI/yui054.ogg"
    yui "「おー！ パレード！ いいね！ あ、隠れメリーちゃん、探しながら行こっか！」"

    hide head
    voice "audio/voice/01/YUK/06/HA/ha040.ogg"
    hachiman "「そうするか……。じゃ、俺が探すから由比ヶ浜は撮影頼むわ」"

    show yui coat mid_center frown
    with dissolve
    show head yui coat face_center frown
    voice "audio/voice/01/YUK/06/YUI/yui055.ogg"
    yui "「あたし期待されてない感じだ！？ 大丈夫だよ、ゆきのんにコツとか教えてもらったし！」"

    hide head
    voice "audio/voice/01/YUK/06/HA/ha041.ogg"
    hachiman "「ああ……さっきそんな話してたな」"

    show yui coat mid_left angry
    with dissolve
    show head yui coat face_left angry
    voice "audio/voice/01/YUK/06/YUI/yui056.ogg"
    yui "「うん！ 任せて、バシバシ見つけちゃうから！」"

    play sound "audio/sfx/steps/se00_03_walking_away_2.ogg"
    hide yui
    with dissolve
    hide head
    hachiman "（コツ聞いたからって急に見つけられるもんでもないんだよなー……）"

    stop sound
    show head yui coat face_right vhappy
    voice "audio/voice/01/YUK/06/YUI/yui057.ogg"
    yui "「あっ！ また見つけた！ 隠れメリーちゃん！」"

    hide head
    hachiman "（えぇ……何この子……マジで見つけるのうまくなってんだけど……。さては戦いの中で成長し続ける天才？）"

    show yui coat far_right vhappy at kan_ch01_stand(720) zorder 3
    with dissolve
    show head yui coat face_right vhappy
    voice "audio/voice/01/YUK/06/YUI/yui058.ogg"
    yui "「ほらほら、見てヒッキー！」"

    hide head
    voice "audio/voice/01/YUK/06/HA/ha042.ogg"
    hachiman "「見えてる見えてる。よく見つけたな」"

    show yui coat far_center vhappy
    with dissolve
    show head yui coat face_center vhappy
    voice "audio/voice/01/YUK/06/YUI/yui059.ogg"
    yui "「えへへ……」"

    show yui coat far_center surprised
    with dissolve
    show head yui coat face_center surprised
    voice "audio/voice/01/YUK/06/YUI/yui060.ogg"
    yui "「ん？ あれ？ あそこって……」"

    hide head
    voice "audio/voice/01/YUK/06/HA/ha043.ogg"
    hachiman "「？ どうかしたのか？」"

    show yui coat mid_center angry at kan_ch01_stand(960)
    with dissolve
    show head yui coat face_center angry
    voice "audio/voice/01/YUK/06/YUI/yui061.ogg"
    yui "「あ、あのね、ヒッキー……ちょっと寄りたいとこあるんだけど、いいかな？」"

    hide head
    voice "audio/voice/01/YUK/06/HA/ha044.ogg"
    hachiman "「おお、どこ？」"

    show yui coat near_right angry
    with dissolve
    show head yui coat face_right angry
    voice "audio/voice/01/YUK/06/YUI/yui062.ogg"
    yui "「こっち！」"

    play sound "audio/sfx/steps/se00_03_walking_away_2.ogg"
    window auto hide
    scene black
    with wipe_left_soft
    pause 0.6
    scene bg theme_park_street evening
    show yui coat mid_right vhappy at kan_ch01_stand(960) zorder 3
    with wipe_left_soft
    show head yui coat face_right vhappy
    voice "audio/voice/01/YUK/06/YUI/yui063.ogg"
    yui "「着いた！」"

    hide head
    voice "audio/voice/01/YUK/06/HA/ha045.ogg"
    hachiman "「来たかった場所ってここか？ ……え、なんもなくない？」"

    show yui coat mid_right blush
    with dissolve
    show head yui coat face_right blush
    voice "audio/voice/01/YUK/06/YUI/yui064.ogg"
    yui "「えっとね……ここも、その……有名なキススポットなの。取材とは関係ないけど、ちょっと寄ってみたいなって思って……」"

    hide head
    voice "audio/voice/01/YUK/06/HA/ha046.ogg"
    hachiman "「マジか。何箇所もいらねぇだろ……」"

    hachiman "（というか、世の中のカップルってそんなあちこちスタンプラリー感覚でキスするもんなの？ 欧米なの？）"

    show yui coat mid_center happy
    with dissolve
    show head yui coat face_center happy
    voice "audio/voice/01/YUK/06/YUI/yui065.ogg"
    yui "「ねぇヒッキー、写真！ 写真撮ろうよ！」"

    hide head
    voice "audio/voice/01/YUK/06/HA/ha047.ogg"
    hachiman "「いや、だから地域イベントの小冊子でこういうスポットは……」"

    show head yui coat face_center happy
    voice "audio/voice/01/YUK/06/YUI/yui066.ogg"
    yui "「……うん、だから取材のためとかじゃなくて」"

    hide head
    voice "audio/voice/01/YUK/06/HA/ha048.ogg"
    hachiman "「え？」"

    show head yui coat face_center happy
    voice "audio/voice/01/YUK/06/YUI/yui067.ogg"
    yui "「……そういうのじゃなくて、撮りたいの」"

    voice "audio/voice/01/YUK/06/YUI/yui068.ogg"
    yui "「あたしが……ヒッキーと」"

    stop music fadeout 0.4
    show yui coat near_center angry
    with dissolve
    hide head
    voice "audio/voice/01/YUK/06/HA/ha049.ogg"
    hachiman "「……え？」"

    play sound "audio/sfx/interactions/se01_12_item_hand_over.ogg"
    play music "audio/bgm/bgm62_savoring_this_joy_loop.ogg"
    window auto hide
    pause 0.6
    scene ev yui_sunset a
    with dissolve
    voice "audio/voice/01/YUK/06/HA/ha050.ogg"
    hachiman "「お、おい。由比ヶ浜……」"

    hachiman "（ち、近い……。さすがにこの距離感は……ちょっといろいろ気になるんだけど……）"

    voice "audio/voice/01/YUK/06/YUI/yui069.ogg"
    yui "「ヒッキー、カメラのほう見て？」"

    voice "audio/voice/01/YUK/06/HA/ha051.ogg"
    hachiman "「…………っ」"

    play sound "audio/sfx/tech/se03_300_camera_shutter.ogg"
    window auto hide
    scene ev yui_sunset b
    with Fade(0.1, 0.0, 0.4, color="#fff")
    voice "audio/voice/01/YUK/06/YUI/yui070.ogg"
    yui "「……なんかヒッキー、顔変」"

    voice "audio/voice/01/YUK/06/HA/ha052.ogg"
    hachiman "「えぇ……今さら顔にダメ出し……？」"

    voice "audio/voice/01/YUK/06/YUI/yui071.ogg"
    yui "「そうじゃなくて！ 表情が固いっていうか、引きつってるっていうか、目が死んでるっていうか」"

    voice "audio/voice/01/YUK/06/HA/ha053.ogg"
    hachiman "「最後のはデフォなんですが……」"

    voice "audio/voice/01/YUK/06/YUI/yui072.ogg"
    yui "「かもだけど！ もっと自然に！」"

    scene ev yui_sunset c
    with dissolve
    voice "audio/voice/01/YUK/06/YUI/yui073.ogg"
    yui "「もう1枚撮るから、ヒッキーも笑って」"

    voice "audio/voice/01/YUK/06/HA/ha054.ogg"
    hachiman "「…………」"

    voice "audio/voice/01/YUK/06/HA/ha055.ogg"
    hachiman "「……こ、こう？」"

    scene ev yui_sunset d
    with dissolve
    "由比ヶ浜が構えたスマホに、俺の締まりのない笑みが映し出される。"

    voice "audio/voice/01/YUK/06/YUI/yui074.ogg"
    yui "「あ、うん、バッチリ！」"

    "我ながら胡散臭いこの作り笑顔の、どこがバッチリなんだ……。"

    "しかし由比ヶ浜からすると、これで及第点らしい。"

    "嬉しそうにはにかんで、由比ヶ浜はシャッターを切った。"

    play sound "audio/sfx/tech/se03_300_camera_shutter.ogg"
    window auto hide
    with Fade(0.1, 0.0, 0.4, color="#fff")
    pause 0.4
    scene black
    with Dissolve(0.5)
    pause 0.6
    scene black
    with dissolve
    show head yui coat face_center sad
    voice "audio/voice/01/YUK/06/YUI/yui075.ogg"
    yui "「……ずるいこと、しちゃったな……」"

    play music "audio/bgm/bgm18_thinking_it_over_loop.ogg"
    window auto hide
    pause 0.7
    scene bg theme_park_street evening
    show yui coat mid_center happy at kan_ch01_stand(960) zorder 3
    with Dissolve(0.5)
    show head yui coat face_center happy
    voice "audio/voice/01/YUK/06/YUI/yui076.ogg"
    yui "「ありがとね、ヒッキー！ 付き合ってくれて！」"

    hide head
    voice "audio/voice/01/YUK/06/HA/ha056.ogg"
    hachiman "「お、おぅ……」"

    show head yui coat face_center happy
    voice "audio/voice/01/YUK/06/YUI/yui077.ogg"
    yui "「今の写真、ヒッキーに送るから」"

    hide head
    voice "audio/voice/01/YUK/06/HA/ha057.ogg"
    hachiman "「いや……俺は別に……」"

    show yui coat mid_right happy
    with dissolve
    show head yui coat face_right happy
    voice "audio/voice/01/YUK/06/YUI/yui078.ogg"
    yui "「あ、もう送っちゃった」"

    hide head
    voice "audio/voice/01/YUK/06/HA/ha058.ogg"
    hachiman "「早っ。え、俺の意思とかは……」"

    show head yui coat face_right happy
    voice "audio/voice/01/YUK/06/YUI/yui079.ogg"
    yui "「え、でも、あたしの意思とかもあるし」"

    hide head
    voice "audio/voice/01/YUK/06/HA/ha059.ogg"
    hachiman "「な、なるほど。確かに……。それはそうだな……。やべぇ普通に論破されたわ。レスバ強くない？」"

    show yui coat mid_right vhappy
    with dissolve
    show head yui coat face_right vhappy
    voice "audio/voice/01/YUK/06/YUI/yui080.ogg"
    yui "「ふふっ、でしょ？」"

    show yui coat mid_center happy
    with dissolve
    show head yui coat face_center happy
    voice "audio/voice/01/YUK/06/YUI/yui081.ogg"
    yui "「……あたしは、ヒッキーにも持っててほしいな」"

    voice "audio/voice/01/YUK/06/YUI/yui082.ogg"
    yui "「……ダメ？」"

    hide head
    voice "audio/voice/01/YUK/06/HA/ha060.ogg"
    hachiman "「……わかった。受け取っておく」"

    show yui coat mid_center vhappy
    with dissolve
    show head yui coat face_center vhappy
    voice "audio/voice/01/YUK/06/YUI/yui083.ogg"
    yui "「……うんっ！」"

    show yui coat mid_left happy
    with dissolve
    show head yui coat face_left happy
    voice "audio/voice/01/YUK/06/YUI/yui084.ogg"
    yui "「あっ、ゆきのんから連絡来てる」"

    hide head
    voice "audio/voice/01/YUK/06/HA/ha061.ogg"
    hachiman "「お、なんだって？」"

    show head yui coat face_left happy
    voice "audio/voice/01/YUK/06/YUI/yui085.ogg"
    yui "「えっとね……体調は良くなったみたい！ それでさっきいろはちゃんたちと合流したから、これからエレクトリックパレードを観に行くって」"

    hide head
    voice "audio/voice/01/YUK/06/HA/ha062.ogg"
    hachiman "「雪ノ下はもう心配なさそうか……。なら、今からそっちと無理に合流する必要もないな」"

    voice "audio/voice/01/YUK/06/HA/ha063.ogg"
    hachiman "「むしろパレードを別地点から撮影したほうが、素材の幅は広がるだろうし」"

    show head yui coat face_left happy
    voice "audio/voice/01/YUK/06/YUI/yui086.ogg"
    yui "「あ、かもね」"

    show yui coat mid_center happy
    with dissolve
    show head yui coat face_center happy
    voice "audio/voice/01/YUK/06/YUI/yui087.ogg"
    yui "「そしたらショップに戻って、先に小町ちゃんへのお土産買っちゃう？ パレードのあとだと混みそうだし」"

    hide head
    voice "audio/voice/01/YUK/06/HA/ha064.ogg"
    hachiman "「そうするかな」"

    show yui coat mid_center vhappy
    with dissolve
    show head yui coat face_center vhappy
    voice "audio/voice/01/YUK/06/YUI/yui088.ogg"
    yui "「うん！ じゃあ行こう！」"

    hide head
    voice "audio/voice/01/YUK/06/HA/ha065.ogg"
    hachiman "「いや、お前は別に雪ノ下たちのほうに合流してもいいぞ。パレードの撮影なら俺ひとりでも事足りるし」"

    show yui coat mid_center pout
    with dissolve
    show head yui coat face_center pout
    voice "audio/voice/01/YUK/06/YUI/yui089.ogg"
    yui "「あー……」"

    show yui coat mid_center vhappy
    with dissolve
    show head yui coat face_center vhappy
    voice "audio/voice/01/YUK/06/YUI/yui090.ogg"
    yui "「……ううん、ヒッキーについてく！」"

    hide head
    voice "audio/voice/01/YUK/06/HA/ha066.ogg"
    hachiman "「あ、そう。なら行くか」"

    show head yui coat face_center vhappy
    voice "audio/voice/01/YUK/06/YUI/yui091.ogg"
    yui "「うん！」"

    hide head
    "そうして俺たちふたりはお土産を買いに行き、その後、1日の終幕を飾るパレードを見届けたのだった。"

    stop music fadeout 1.0
    scene black
    with Dissolve(0.5)
    pause 2.4
    return
