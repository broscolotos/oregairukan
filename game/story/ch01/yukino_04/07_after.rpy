label ch01_yukino_04_after:
    scene bg theme_park_street day at kan_cam(2.5, 1141, 243.2)
    with dissolve
    voice "audio/voice/01/YUK/04/HA/ha048.ogg"
    hachiman "「お、あったあった……」"

    play sound "audio/sfx/tech/se03_300_camera_shutter.ogg"
    show head yui coat face_center surprised
    voice "audio/voice/01/YUK/04/YUI/yui055.ogg"
    yui "「ヒッキー？ 何撮ってるの？」"

    hide head
    voice "audio/voice/01/YUK/04/HA/ha049.ogg"
    hachiman "「いや、《隠れおしゃまキャットメリーちゃん》を見つけたから記録用にな」"

    "隠れおしゃまキャットメリーちゃん——園内のそこかしこに、こっそり刻印された猫のマークだ。"

    "宝探しゲーム的な遊び要素として親しまれており、イベント中の期間限定のものも多い。"

    window auto hide
    pause 0.8
    scene bg theme_park_street day
    show yukino coat mid_right pout at kan_ch01_stand(552) zorder 3
    show yui coat mid_center happy at kan_ch01_stand(1368) zorder 2
    with dissolve
    show head yukino coat face_right pout
    voice "audio/voice/01/YUK/04/YUK/yuk074.ogg"
    yukino "「さっきから立ち止まって写真を撮っていると思ったら……そんなことをしていたのね」"

    show yui coat mid_center surprised
    with dissolve
    show head yui coat face_center surprised
    voice "audio/voice/01/YUK/04/YUI/yui056.ogg"
    yui "「えぇっ！？ ヒッキー、もう何個も見つけてるの？」"

    hide head
    voice "audio/voice/01/YUK/04/HA/ha050.ogg"
    hachiman "「おう、これで27個目だ。ちなみにバレンタイン限定のも何個か見つけた」"

    show head yui coat face_center surprised
    voice "audio/voice/01/YUK/04/YUI/yui057.ogg"
    yui "「そんなにっ！？ すごっ。あたし全然気付かなかった」"

    show yukino coat mid_center sly
    with dissolve
    show head yukino coat face_center sly
    voice "audio/voice/01/YUK/04/YUK/yuk075.ogg"
    yukino "「さすがね比企谷くん、普段からよく下を向いて歩いているだけあるわ」"

    hide head
    voice "audio/voice/01/YUK/04/HA/ha051.ogg"
    hachiman "「ふっ、まぁな」"

    show yukino coat mid_right frown
    show yui coat mid_center pout
    with dissolve
    show head yui coat face_center pout
    voice "audio/voice/01/YUK/04/YUI/yui058.ogg"
    yui "「そこ誇るところ！？」"

    show yukino coat mid_right pout
    with dissolve
    show head yukino coat face_right pout
    voice "audio/voice/01/YUK/04/YUK/yuk076.ogg"
    yukino "「……比企谷くん。今まで撮った分を見せてもらえるかしら？」"

    hide head
    voice "audio/voice/01/YUK/04/HA/ha052.ogg"
    hachiman "「ん？ あぁ、別にいいけど……」"

    play sound "audio/sfx/tech/se03_01_message_send.ogg"
    hide yukino
    with dissolve
    show head yui coat face_center pout
    voice "audio/voice/01/YUK/04/YUI/yui059.ogg"
    yui "「ゆきのん、どうしたの？」"

    show head yukino coat face_right stare
    voice "audio/voice/01/YUK/04/YUK/yuk077.ogg"
    yukino "「比企谷くんがどの隠れメリーちゃんを見つけたのか、少し確認したかっただけ」"

    show yukino coat mid_right stare at kan_ch01_stand(552) zorder 3
    with dissolve
    voice "audio/voice/01/YUK/04/YUK/yuk078.ogg"
    yukino "「……比企谷くん。3つほど見落としている箇所があったわ」"

    show yui coat mid_center surprised
    with dissolve
    hide head
    voice "audio/voice/01/YUK/04/HA/ha053.ogg"
    hachiman "「え……？」"

    show head yukino coat face_right stare
    voice "audio/voice/01/YUK/04/YUK/yuk079.ogg"
    yukino "「ツリーの幹にひとつ、柵の文様の中にひとつ、ホラーハウスの入り口の装飾の中でひとつ……どれも写真を撮っていなかったでしょう？」"

    hide head
    voice "audio/voice/01/YUK/04/HA/ha054.ogg"
    hachiman "「なん……だと」"

    hachiman "（一応上のほうにあるのも探してたんだけどな……全然気づかなかった……）"

    show head yui coat face_center surprised
    voice "audio/voice/01/YUK/04/YUI/yui060.ogg"
    yui "「えー、すごっ！ ゆきのん、よく知ってるね。怖っ」"

    show yukino coat mid_center unimpressed
    with dissolve
    show head yukino coat face_center unimpressed
    $ kan_face_at(1.6, "yukino frown")
    voice "audio/voice/01/YUK/04/YUK/yuk080.ogg"
    show yukino speaking
    yukino "「たいしたことでもな……え？ こ、怖？ え？」"
    show yukino -speaking

    hide head
    voice "audio/voice/01/YUK/04/HA/ha055.ogg"
    hachiman "「や、普通に怖いだろ。なにお前、まとめサイトの管理人？」"

    show yukino coat mid_right blush
    with dissolve
    show head yukino coat face_right blush
    voice "audio/voice/01/YUK/04/YUK/yuk081.ogg"
    yukino "「これくらい一般常識の範疇よ」"

    hide head
    hachiman "（いやいや……『それどこの国の常識なんだよ。夢の国の？』）"

    show yukino coat mid_right pout
    show yui coat mid_center happy
    with dissolve
    show head yukino coat face_right pout
    voice "audio/voice/01/YUK/04/YUK/yuk082.ogg"
    yukino "「とはいえ、バレンタイン限定のものは私も把握していないけれどね」"

    show yui coat mid_left happy
    with dissolve
    show head yui coat face_left happy
    voice "audio/voice/01/YUK/04/YUI/yui061.ogg"
    yui "「じゃあ誰が1番たくさん見つけられるか競争しよ！」"

    show head yukino coat face_right pout
    voice "audio/voice/01/YUK/04/YUK/yuk083.ogg"
    yukino "「あくまで取材の一環、ということであれば仕方ないわね。受けて立ちましょう」"

    show yui coat mid_center happy
    with dissolve
    show head yui coat face_center happy
    voice "audio/voice/01/YUK/04/YUI/yui062.ogg"
    yui "「ヒッキーも！」"

    hide head
    voice "audio/voice/01/YUK/04/HA/ha056.ogg"
    hachiman "「はいはい」"

    show yukino coat mid_center stare
    with dissolve
    show head yukino coat face_center stare
    voice "audio/voice/01/YUK/04/YUK/yuk084.ogg"
    yukino "「今まで見つけた分はノーカウントよ、比企谷くん。フェアにいきましょう」"

    hide head
    hachiman "（細かっ、ほんと勝負事好きね……）"

    show head yui coat face_center happy
    voice "audio/voice/01/YUK/04/YUI/yui063.ogg"
    yui "「それじゃあ、行こうっ！」"

    window auto hide
    play sound "audio/sfx/steps/se00_11_group_walking_away_2_ringing.ogg"
    scene black
    with wipe_right_soft
    pause 1.0
    play music "audio/bgm/bgm41_peaceful_days_are_precious_loop.ogg"
    scene bg theme_park_street day
    with wipe_right_soft
    hide head
    "隠れおしゃまキャットメリーちゃんを探しつつ、園内を取材して回る。"

    stop sound
    "その道中、俺はとある土産物のショップの前で足を止めた。"

    voice "audio/voice/01/YUK/04/HA/ha057.ogg"
    hachiman "「……ここ、結構広いな」"

    show yukino coat mid_right pout at kan_ch01_stand(552) zorder 3
    show yui coat mid_center happy at kan_ch01_stand(1368) zorder 2
    with dissolve
    show head yui coat face_center happy
    voice "audio/voice/01/YUK/04/YUI/yui064.ogg"
    yui "「うん、園内で1番大きいお店……じゃなかったっけ？」"

    show head yukino coat face_right pout
    voice "audio/voice/01/YUK/04/YUK/yuk085.ogg"
    yukino "「園内のショップはそれぞれ個性があるのだけれど、ここなら季節限定グッズの取り扱いもあるし、その品揃えも豊富だから。グッズを選ぶにはうってつけの場所ね」"

    hide head
    voice "audio/voice/01/YUK/04/HA/ha058.ogg"
    hachiman "「へぇ……」"

    show head yukino coat face_right pout
    voice "audio/voice/01/YUK/04/YUK/yuk086.ogg"
    yukino "「取材にもうってつけだと思うけれど、寄っていく？」"

    hide head
    voice "audio/voice/01/YUK/04/HA/ha059.ogg"
    hachiman "「ああ」"

    show head yukino coat face_right pout
    voice "audio/voice/01/YUK/04/YUK/yuk087.ogg"
    yukino "「では、どんなバレンタイン限定グッズがあるか取材していきましょうか」"

    window auto hide
    scene black
    with wipe_left_soft
    pause 0.6
    play sound "audio/sfx/doors/se04_305_store_door_chime.ogg"
    scene bg valentine_display day
    with wipe_right_soft
    show head yui coat face_right vhappy
    pause 2.2
    voice "audio/voice/01/YUK/04/YUI/yui065.ogg"
    yui "「わー！ さすがバレンタインだね〜！ チョコ系のお菓子とかも多いけど、カップル向けのグッズもめっちゃある！」"

    show yukino coat mid_right pout at kan_ch01_stand(552) zorder 3
    show yui coat mid_center happy at kan_ch01_stand(1368) zorder 2
    with dissolve
    show head yui coat face_center happy
    voice "audio/voice/01/YUK/04/YUI/yui066.ogg"
    yui "「ヒッキーはどれが気になる？」"

    hide head
    voice "audio/voice/01/YUK/04/HA/ha060.ogg"
    hachiman "「そうだな……とりあえず実用性の高そうな4色ボールペンとか、付箋あたりが良いんじゃないかな〜と俺は思ってる」"

    show yukino coat mid_right frown
    show yui coat mid_center pout
    with dissolve
    show head yui coat face_center pout
    voice "audio/voice/01/YUK/04/YUI/yui067.ogg"
    yui "「……それ、全然バレンタインでもカップル向けでもなくない？」"

    hide head
    voice "audio/voice/01/YUK/04/HA/ha061.ogg"
    hachiman "「ああ、小町へのお土産だからな」"

    show yukino coat mid_center unimpressed
    show yui coat mid_right unimpressed
    with dissolve
    show head yui coat face_right unimpressed
    voice "audio/voice/01/YUK/04/YUI/yui068.ogg"
    yui "「取材とまったく関係なかった！」"

    show head yukino coat face_center unimpressed
    voice "audio/voice/01/YUK/04/YUK/yuk088.ogg"
    yukino "「はぁ……、そういうことだったの」"

    hide head
    voice "audio/voice/01/YUK/04/HA/ha062.ogg"
    hachiman "「や、すまん。もちろん取材のためってのもあるんだが、小町からお土産を頼まれててな」"

    voice "audio/voice/01/YUK/04/HA/ha063.ogg"
    hachiman "「取材最優先で構わないから、もし小町に良さそうなもんがあったら言ってくれるとありがたい」"

    show yukino coat mid_right vhappy
    show yui coat mid_center vhappy
    with dissolve
    show head yui coat face_center vhappy
    voice "audio/voice/01/YUK/04/YUI/yui069.ogg"
    yui "「うん！ オッケー！」"

    show head yukino coat face_right vhappy
    voice "audio/voice/01/YUK/04/YUK/yuk089.ogg"
    yukino "「ええ、わかったわ」"

    window auto hide
    scene black
    with ImageDissolve(im.Scale("images/mask/checker_diagonal.webp", config.screen_width, config.screen_height), 0.6, 32)
    pause 0.3
    scene bg valentine_display day at kan_cam(2, 20, 284)
    with ImageDissolve(im.Scale("images/mask/checker_diagonal.webp", config.screen_width, config.screen_height), 0.6, 32)
    show head yui coat face_right happy
    voice "audio/voice/01/YUK/04/YUI/yui070.ogg"
    yui "「小町ちゃんへのお土産はこのあたりかな」"

    hide head
    voice "audio/voice/01/YUK/04/HA/ha064.ogg"
    hachiman "「おお。助かる。今買っちゃうと荷物になるから、帰りに買うわ」"

    show head yukino coat face_right pout
    voice "audio/voice/01/YUK/04/YUK/yuk090.ogg"
    yukino "「喜んでくれるといいけれど」"

    hide head
    voice "audio/voice/01/YUK/04/HA/ha065.ogg"
    hachiman "「ああ、大丈夫だ。お前らのチョイスってだけでもう宝物だよ、小町にとっちゃ」"

    show head yukino coat face_right vhappy
    voice "audio/voice/01/YUK/04/YUK/yuk091.ogg"
    yukino "「大げさ」"

    hide head
    voice "audio/voice/01/YUK/04/HA/ha066.ogg"
    hachiman "「……これが大げさじゃないんだよ……。だから俺は、お前らが妬ましいんだよなぁ……」"

    show head yui coat face_left sad
    voice "audio/voice/01/YUK/04/YUI/yui071.ogg"
    yui "「！？ ガチっぽくて怖いよ、ヒッキー！」"

    window auto hide
    pause 0.8
    scene bg valentine_display day
    show yukino coat mid_right pout at kan_ch01_stand(552) zorder 3
    show yui coat mid_center happy at kan_ch01_stand(1368) zorder 2
    with dissolve
    hide head
    voice "audio/voice/01/YUK/04/HA/ha067.ogg"
    hachiman "「ま、ともあれサンキュ」"

    voice "audio/voice/01/YUK/04/MX/mx000.ogg"
    show yukino speaking
    show yui speaking
    "ふたり" "「ええ」\n「うん！」"
    show yukino -speaking
    show yui -speaking

    show yui coat mid_right vhappy
    with dissolve
    show head yui coat face_right vhappy
    voice "audio/voice/01/YUK/04/YUI/yui073.ogg"
    yui "「でさぁ！ 取材用のグッズなんだけど、これとか良くない！？」"

    hide head
    voice "audio/voice/01/YUK/04/HA/ha068.ogg"
    hachiman "「キーホルダーにマグカップにスマホケースか……」"

    show head yui coat face_right vhappy
    voice "audio/voice/01/YUK/04/YUI/yui074.ogg"
    yui "「うん！ お手頃だし！ 全部ペアになってるし！ めっちゃバレンタインって感じ！」"

    hide head
    hachiman "（あぁいるよね。そういうお揃いのグッズを使ってるカップル。でも別れた時に悲惨じゃなーい？）"

    show yui coat mid_left happy
    with dissolve
    show head yui coat face_left happy
    voice "audio/voice/01/YUK/04/YUI/yui075.ogg"
    yui "「ねぇ、これいいよね？ ゆきのん？」"

    show yukino coat mid_right frown
    with dissolve
    show head yukino coat face_right frown
    voice "audio/voice/01/YUK/04/YUK/yuk093.ogg"
    yukino "「そうね……。個人的には、そういう《如何にも》という感じのペアグッズは少し恥ずかしいというか……」"

    show yui coat mid_center pout
    with dissolve
    show head yui coat face_center pout
    voice "audio/voice/01/YUK/04/YUI/yui076.ogg"
    yui "「あー……ゆきのんってあんまりそういうの好きじゃなさそう」"

    hide head
    hachiman "（ペアのキーホルダーを持ってる雪ノ下……これは確かに、らしくはないな）"

    show yui coat mid_left happy
    with dissolve
    show head yui coat face_left happy
    voice "audio/voice/01/YUK/04/YUI/yui077.ogg"
    yui "「じゃあ、ゆきのん的にはどういうのが良いと思う？」"

    show yukino coat mid_center pout
    with dissolve
    show head yukino coat face_center pout
    voice "audio/voice/01/YUK/04/YUK/yuk094.ogg"
    yukino "「そうね……」"

    voice "audio/voice/01/YUK/04/YUK/yuk095.ogg"
    yukino "「もっとこう、シンプルで、控えめで、さりげないような……」"

    show yukino coat mid_right blush
    with dissolve
    show head yukino coat face_right blush
    voice "audio/voice/01/YUK/04/YUK/yuk096.ogg"
    yukino "「たとえばそう、あそこのショーケースにあるペアリング、とか……」"

    show yui coat mid_center surprised
    with dissolve
    hide head
    voice "audio/voice/01/YUK/04/MX/mx001.ogg"
    "ふたり" "「は……」\n「へ……」"

    show head yukino coat face_right blush
    voice "audio/voice/01/YUK/04/YUK/yuk097.ogg"
    yukino "「他にはそうね。あっちのペアネックレスなんかも、良い、と思う……」"

    hide head
    voice "audio/voice/01/YUK/04/HA/ha070.ogg"
    hachiman "「…………」"

    hachiman "（……いやいやいや、ちょっと待って。え、なに？ 雪ノ下、ペアアイテム自体はアリな人なの？）"

    hachiman "（しかもリングだのネックレスだの、重っ。むしろ逆にガチ感出てて、おっっっもっっっっ）"

    hachiman "（……いや、しかし、この重くてめんどくさい感じは逆に雪ノ下っぽい気もするな）"

    show yukino coat mid_center avoid
    with dissolve
    show head yukino coat face_center avoid
    voice "audio/voice/01/YUK/04/YUK/yuk098.ogg"
    yukino "「こういうのを選んだことがないから、……もしかして、変、だった？」"

    show yui coat mid_left happy
    with dissolve
    show head yui coat face_left happy
    voice "audio/voice/01/YUK/04/YUI/yui079.ogg"
    yui "「う、ううん！ 全然そんなことないよ！ ああいうキラキラしてるのいいと思う！ ふたりの世界って感じして、ちょっと、憧れるし……」"

    show yukino coat mid_center concerned
    with dissolve
    show head yukino coat face_center concerned
    voice "audio/voice/01/YUK/04/YUK/yuk099.ogg"
    yukino "「そう？ なら、いいのだけれど……」"

    hide head
    voice "audio/voice/01/YUK/04/HA/ha072.ogg"
    hachiman "「……まぁ、いろんなタイプのグッズを紹介しておけば、それっぽい記事にはなるんじゃないか」"

    show yukino coat mid_right pout
    show yui coat mid_center happy
    with dissolve
    show head yui coat face_center happy
    voice "audio/voice/01/YUK/04/YUI/yui080.ogg"
    yui "「だよねだよね。あたしもそう思う！」"

    show head yukino coat face_right pout
    voice "audio/voice/01/YUK/04/YUK/yuk100.ogg"
    yukino "「そう」"

    show yukino coat mid_right stare
    with dissolve
    show head yukino coat face_right stare
    voice "audio/voice/01/YUK/04/YUK/yuk101.ogg"
    yukino "「では、私と由比ヶ浜さんが選んだものはどちらも紙面に載せる方向で進めましょうか」"

    show yukino coat mid_center stare
    with dissolve
    show head yukino coat face_center stare
    voice "audio/voice/01/YUK/04/YUK/yuk102.ogg"
    yukino "「有意義な取材だったわね」"

    hide head
    hachiman "（いやほんと。雪ノ下の激重な一面を再確認できて、大変有意義でございました）"

    window auto hide
    play sound "audio/sfx/doors/se04_305_store_door_chime.ogg"
    scene black
    with wipe_right_soft
    pause 0.8
    scene bg theme_park_street day
    with wipe_right_soft
    "バレンタイン限定グッズの取材を終え、小町のお土産の目星もつけて、俺たちはショップをあとにした。"

    "そして引き続き、アトラクションの取材をしながら、隠れメリーちゃん探しを再開する。"

    stop sound
    show yukino coat mid_right pout at kan_ch01_stand(552) zorder 3
    show yui coat mid_center happy at kan_ch01_stand(1368) zorder 2
    with dissolve
    show head yukino coat face_right pout
    voice "audio/voice/01/YUK/04/YUK/yuk103.ogg"
    yukino "「由比ヶ浜さん、あそこにもあるわ」"

    show yui coat mid_right surprised
    with dissolve
    show head yui coat face_right surprised
    voice "audio/voice/01/YUK/04/YUI/yui081.ogg"
    yui "「あ、すごーい！ ゆきのん、本当に見つけるの得意だね！」"

    show head yukino coat face_right pout
    voice "audio/voice/01/YUK/04/YUK/yuk104.ogg"
    yukino "「自分が運営側だったらどこに隠すか……そう考えながら探すと、意外と見つかるものよ」"

    show yui coat mid_center angry
    with dissolve
    show head yui coat face_center angry
    voice "audio/voice/01/YUK/04/YUI/yui082.ogg"
    yui "「なるほど、相手の考えを先読みするんだ。心理戦だね！ なら得意かも！」"

    show yukino coat mid_center frown
    with dissolve
    show head yukino coat face_center frown
    voice "audio/voice/01/YUK/04/YUK/yuk105.ogg"
    yukino "「……そ、そうね。得意……よね？ 健闘を祈るわ」"

    show yukino coat mid_right stare
    with dissolve
    show head yukino coat face_right stare
    voice "audio/voice/01/YUK/04/YUK/yuk106.ogg"
    yukino "「けれど由比ヶ浜さん？ 隠れメリーちゃんだけじゃなく、取材できそうな場所も探してね？」"

    show yui coat mid_center pout
    with dissolve
    show head yui coat face_center pout
    voice "audio/voice/01/YUK/04/YUI/yui083.ogg"
    yui "「わ、わかってるよ！ ちゃんと探してるから大丈夫！」"

    hide head
    hachiman "（おっとぉ？ 今の反応について審議が必要ですね。絶対忘れてたでしょ、この子。こんなの審議必要ないんだよなぁ）"

    show yui coat mid_center angry
    with dissolve
    show head yui coat face_center angry
    $ kan_face_at(5.8, "yui surprised")
    voice "audio/voice/01/YUK/04/YUI/yui084.ogg"
    show yui speaking
    yui "「取材場所だよね……えっと、えっと……あっ！」"
    show yui -speaking

    stop music fadeout 0.4
    play sound "audio/sfx/steps/se00_03_walking_away_2.ogg"
    hide yui
    show yukino coat mid_right surprised
    with dissolve
    show head yukino coat face_right surprised
    voice "audio/voice/01/YUK/04/YUK/yuk107.ogg"
    yukino "「由比ヶ浜さん、急にどうしたの？」"

    show head yui coat face_center happy
    voice "audio/voice/01/YUK/04/YUI/yui085.ogg"
    yui "「あ、ごめんごめん！ こことか取材の記事にしやすいんじゃないかなって思って」"

    play music "audio/bgm/bgm55_yukino_the_ice_queen_loop.ogg"
    show yukino coat mid_right blush
    with dissolve
    show head yukino coat face_right blush
    voice "audio/voice/01/YUK/04/YUK/yuk108.ogg"
    yukino "「……っ。この広場って……」"

    hide head
    voice "audio/voice/01/YUK/04/HA/ha073.ogg"
    hachiman "「……なに、なんかあんの？ ここ」"

    show yui coat mid_center happy at kan_ch01_stand(1368) zorder 2
    with dissolve
    show head yui coat face_center happy
    voice "audio/voice/01/YUK/04/YUI/yui086.ogg"
    yui "「ヒッキー知らないの！？ ここ、ランドでめっちゃ有名なスポットだよ！」"

    hide head
    voice "audio/voice/01/YUK/04/HA/ha074.ogg"
    hachiman "「ほう、なんのスポット」"

    show yui coat mid_center surprised
    with dissolve
    show head yui coat face_center surprised
    $ kan_face_at(3.0, "yui blush")
    voice "audio/voice/01/YUK/04/YUI/yui087.ogg"
    show yui speaking
    yui "「え。……えっと、き、キススポット……」"
    show yui -speaking

    hide head
    voice "audio/voice/01/YUK/04/HA/ha075.ogg"
    hachiman "「ほーん……。なんだそれ……そんなの知るわけねぇだろ……」"

    show yui coat mid_center happy
    with dissolve
    show head yui coat face_center happy
    voice "audio/voice/01/YUK/04/YUI/yui088.ogg"
    yui "「そ、それだけじゃなくて……。静かで落ち着いてるし、花火もよく見える、……とかでも有名なんだって」"

    hide head
    hachiman "（有名なら人でごった返すんじゃないの？ そんな中でキスするの？ 破廉恥！ 破廉恥ですよ！ 世の中のカップルたち鋼のメンタルすぎるだろ……。俺には一生無理だわ）"

    show head yui coat face_center happy
    voice "audio/voice/01/YUK/04/YUI/yui089b.ogg"
    yui "「夜のほうが良いかもしれないけど、一応写真撮っておこうよ！」"

    hide head
    voice "audio/voice/01/YUK/04/HA/ha076.ogg"
    hachiman "「あ、あぁ」"

    show yukino coat mid_right surprised
    with dissolve
    show head yukino coat face_right surprised
    voice "audio/voice/01/YUK/04/YUK/yuk109.ogg"
    yukino "「ちょっと待って、由比ヶ浜さん」"

    show yukino coat mid_center sad
    with dissolve
    show head yukino coat face_center sad
    voice "audio/voice/01/YUK/04/YUK/yuk110a.ogg"
    yukino "「……その、確かに有名なスポットではあるのだけれど……地域イベントの小冊子に、そういうスポットの記事を書くのはどうなのかしら？」"

    voice "audio/voice/01/YUK/04/YUK/yuk110b.ogg"
    yukino "「一応、高校生らしさも求められているわけだし……」"

    show yui coat mid_left pout
    with dissolve
    show head yui coat face_left pout
    voice "audio/voice/01/YUK/04/YUI/yui090.ogg"
    yui "「あ、そうだね……。そういうのはあんまり良くないか」"

    show yukino coat mid_right stare
    with dissolve
    show head yukino coat face_right stare
    voice "audio/voice/01/YUK/04/YUK/yuk111.ogg"
    yukino "「ええ」"

    voice "audio/voice/01/YUK/04/YUK/yuk112.ogg"
    yukino "「……案そのものは悪くないと思うのだけれどね」"

    show yui coat mid_left surprised
    with dissolve
    show head yui coat face_left surprised
    voice "audio/voice/01/YUK/04/YUI/yui091.ogg"
    yui "「え？」"

    show head yukino coat face_right stare
    voice "audio/voice/01/YUK/04/YUK/yuk113.ogg"
    yukino "「私たちが高校生じゃなければ、迷わず候補に入れていたと思うわ」"

    hide head
    voice "audio/voice/01/YUK/04/HA/ha077.ogg"
    hachiman "「…………」"

    show head yukino coat face_right stare
    voice "audio/voice/01/YUK/04/YUK/yuk114.ogg"
    yukino "「こういうシチュエーションは誰しも憧れるでしょうし……カップルだったら押さえておきたい情報だものね」"

    show head yui coat face_left surprised
    $ kan_face_at(1.6, "yui mid_center vhappy")
    voice "audio/voice/01/YUK/04/YUI/yui092.ogg"
    show yui speaking
    yui "「…………ふふっ」"
    show yui -speaking

    show yukino coat mid_right surprised
    with dissolve
    show head yukino coat face_right surprised
    voice "audio/voice/01/YUK/04/YUK/yuk115.ogg"
    yukino "「ど、どうかした？」"

    show head yui coat face_center vhappy
    voice "audio/voice/01/YUK/04/YUI/yui093.ogg"
    yui "「あ、ううん。……なんか、可愛かったから」"

    show yukino coat mid_right frown
    with dissolve
    show head yukino coat face_right frown
    voice "audio/voice/01/YUK/04/YUK/yuk116.ogg"
    yukino "「はい？」"

    show head yui coat face_center vhappy
    voice "audio/voice/01/YUK/04/YUI/yui094.ogg"
    yui "「お土産屋さんでも思ったんだけど……ゆきのんって結構乙女チックっていうか、ロマンチックなところあるじゃん？ それがいいなーって」"

    show yukino coat mid_center avoid
    with dissolve
    show head yukino coat face_center avoid
    voice "audio/voice/01/YUK/04/YUK/yuk117.ogg"
    yukino "「べ、別にそんなことないと思うけれど……」"

    show yui coat mid_center happy
    with dissolve
    show head yui coat face_center happy
    voice "audio/voice/01/YUK/04/YUI/yui095.ogg"
    yui "「いやいやそんなことあるから。ね、ヒッキー？」"

    hide head
    voice "audio/voice/01/YUK/04/HA/ha078.ogg"
    hachiman "「えぇ……、そこで俺に振るの……」"

    voice "audio/voice/01/YUK/04/HA/ha079.ogg"
    hachiman "「……まぁ、別に意外ではないけどな」"

    show yui zorder 0
    show yukino coat mid_center avoid as yukino_back at kan_ch01_stand(552) zorder 0
    show expression Solid("#000000a3") as dim zorder 0
    show yukino coat near_center avoid at kan_ch01_stand(960) zorder 1
    with dissolve
    "実際、別に意外ではない。普段はクールで超然とした印象が強いせいで忘れがちだが……、雪ノ下にそうした一面があるのはわかっている。"

    "猫だのパンさんだのと可愛いのが好きで、そのくせ、それを殊更に隠そうとするあたりからも、少女然とした趣味は察せられる。"

    hide yukino_back
    hide dim
    show yui zorder 2
    show yukino coat mid_center avoid at kan_ch01_stand(552) zorder 3
    with dissolve
    "——そのことに気づく程度には、同じ時間を重ねてきたのだ。俺たちは。"

    show yui coat mid_left happy
    with dissolve
    show head yui coat face_left happy
    voice "audio/voice/01/YUK/04/YUI/yui096.ogg"
    yui "「そうだよ、むしろもっと押してこ？ 乙女チック」"

    show head yukino coat face_center avoid
    voice "audio/voice/01/YUK/04/YUK/yuk118.ogg"
    yukino "「や、やめて由比ヶ浜さん、さすがに恥ずかしいから……」"

    voice "audio/voice/01/YUK/04/YUK/yuk119.ogg"
    yukino "「乙女チックとか、ロマンチックとか、全然そんなこと……」"

    show yukino coat mid_left blush
    with dissolve
    show head yukino coat face_left blush
    voice "audio/voice/01/YUK/04/YUK/yuk120.ogg"
    yukino "「…………」"

    hide yui
    show yukino coat mid_left blush at kan_ch01_stand(960)
    with dissolve
    hide head
    "ぽしょぽしょと独りごちながら、雪ノ下はちらちらと俺に視線を寄越してくる。"

    voice "audio/voice/01/YUK/04/HA/ha080.ogg"
    hachiman "「……なに？」"

    show head yukino coat face_left blush
    voice "audio/voice/01/YUK/04/YUK/yuk121.ogg"
    yukino "「いえ、その……」"

    voice "audio/voice/01/YUK/04/YUK/yuk122.ogg"
    yukino "「……変じゃ、ない……？ 私が、そういうのに憧れていたりするの……」"

    hide head
    voice "audio/voice/01/YUK/04/HA/ha081.ogg"
    hachiman "「や、個人の趣味嗜好なんだから、別に全然いいだろ」"

    show head yukino coat face_left blush
    voice "audio/voice/01/YUK/04/YUK/yuk123.ogg"
    yukino "「そう……」"

    hide head
    voice "audio/voice/01/YUK/04/HA/ha082.ogg"
    hachiman "「それに、そういうとこがあったほうが、可愛げがあるって印象になるんじゃねぇの。一般論としても」"

    show yukino coat mid_left surprised
    with dissolve
    show head yukino coat face_left surprised
    voice "audio/voice/01/YUK/04/YUK/yuk124.ogg"
    yukino "「…………っ」"

    show yukino coat mid_left blush
    with dissolve
    show head yukino coat face_left blush
    voice "audio/voice/01/YUK/04/YUK/yuk125.ogg"
    yukino "「……そ、そう」"

    hide head
    voice "audio/voice/01/YUK/04/HA/ha083.ogg"
    hachiman "「お、おう……」"

    show head yukino coat face_left blush
    voice "audio/voice/01/YUK/04/YUK/yuk126.ogg"
    yukino "「…………」"

    hide head
    voice "audio/voice/01/YUK/04/HA/ha084.ogg"
    hachiman "「…………っ」"

    hachiman "（は？ こいつ、なんでマジ照れしてんの？ そこで黙られると、気まずいだろ。こっちだって意識しちゃうでしょ？）"

    hachiman "（ていうか、マジなんだよこいつ。自分で聞いたくせに意識して照れ照れしちゃうの可愛いが過ぎるだろやめろ）"

    show head yui coat face_center pout
    voice "audio/voice/01/YUK/04/YUI/yui097.ogg"
    yui "「…………」"

    show yukino coat mid_left blush at kan_ch01_stand(552)
    show yui coat mid_left vhappy at kan_ch01_stand(1368) zorder 2
    with dissolve
    show head yui coat face_left vhappy
    voice "audio/voice/01/YUK/04/YUI/yui098.ogg"
    yui "「……それじゃ、別のとこ行こっか！」"

    show yukino coat mid_right pout
    with dissolve
    hide head
    voice "audio/voice/01/YUK/04/HA/ha085.ogg"
    hachiman "「お、おう、だな」"

    show head yukino coat face_right pout
    voice "audio/voice/01/YUK/04/YUK/yuk127.ogg"
    yukino "「そうね」"

    show head yui coat face_left vhappy
    voice "audio/voice/01/YUK/04/YUI/yui099.ogg"
    yui "「うん！ レッツゴー！」"

    window auto hide
    play sound "audio/sfx/steps/se00_11_group_walking_away_2_ringing.ogg"
    scene ending blank_b
    with Dissolve(0.5)
    pause 2.6
    play music "audio/bgm/bgm61_whoever_has_fun_wins_loop.ogg"
    scene bg sky day
    with dissolve
    hide head
    "その後も引き続き、園内のアトラクションを実際に体験しながら取材して回った。"

    show head yui coat face_right happy
    voice "audio/voice/01/YUK/04/YUI/yui100.ogg"
    yui "「さっきのとこも楽しかったね〜。次はどうしよっか？」"

    show head yukino coat face_right pout
    voice "audio/voice/01/YUK/04/YUK/yuk128.ogg"
    yukino "「私はこのまま次のアトラクションに行くでも構わないのだけれど……」"

    show head yui coat face_center happy
    voice "audio/voice/01/YUK/04/YUI/yui101.ogg"
    yui "「ヒッキーは？」"

    hide head
    voice "audio/voice/01/YUK/04/HA/ha086.ogg"
    hachiman "「……正直、少し疲れたな。アトラクション続きだったし……。結構回ったし、もう十分じゃない？ 帰っていい？」"

    show head yui coat face_right annoyed
    voice "audio/voice/01/YUK/04/YUI/yui102.ogg"
    yui "「ダメに決まってるから！！ まだまだ取材しないといけないところ、いっぱいあるんだから！」"

    hide head
    voice "audio/voice/01/YUK/04/HA/ha087.ogg"
    hachiman "「いや、それはそうなんだが……。ほら、記事もアトラクションばかりだと飽きるだろうし、園内で売ってる食べものとか飲みものも取材したりね？」"

    show head yukino coat face_center sad
    voice "audio/voice/01/YUK/04/YUK/yuk129.ogg"
    yukino "「はぁ……屁理屈だけは一人前ね。的を射ている分タチが悪いわ」"

    hide head
    voice "audio/voice/01/YUK/04/HA/ha088.ogg"
    hachiman "「だろ？ 事実、少し小腹が空いてるのもある」"

    show head yui coat face_center happy
    voice "audio/voice/01/YUK/04/YUI/yui103.ogg"
    yui "「あ……言われてみると、あたしもちょっと空いてるかも……。それに、ずっと叫んだりしてたから、何か飲みものも欲しいかな……」"

    show head yukino coat face_right pout
    voice "audio/voice/01/YUK/04/YUK/yuk130.ogg"
    yukino "「……そうね。私も少し喉が渇いたかしら」"

    hide head
    voice "audio/voice/01/YUK/04/HA/ha089.ogg"
    hachiman "「じゃあ一旦休憩ってことで」"

    voice "audio/voice/01/YUK/04/MX/mx002.ogg"
    "ふたり" "「ええ」\n「うん！」"

    show head yukino coat face_right pout
    voice "audio/voice/01/YUK/04/YUK/yuk132.ogg"
    yukino "「では、近くの売店で何か写真映えするものを……」"

    show head yui coat face_center vhappy
    voice "audio/voice/01/YUK/04/YUI/yui105.ogg"
    yui "「あ、はいはいはい！ チュロスなんてどうかな？ ディスティニーランドに来たーって写真が上がってるの、よくSNSで見るし」"

    hide head
    voice "audio/voice/01/YUK/04/HA/ha090a.ogg"
    hachiman "「あぁ、如何にもパリピな奴らが自撮りしてるアレな」"

    voice "audio/voice/01/YUK/04/HA/ha090b.ogg"
    hachiman "「チュロス美味しい〜とか言っておきながら、わたし可愛いアピールとか、写真で恋人の存在匂わせてこんな私にも理解ある彼くんがいるマウントとかに必死なやつ」"

    show head yui coat face_right surprised
    voice "audio/voice/01/YUK/04/YUI/yui106.ogg"
    yui "「すごい偏見だ！？ じ、純粋にふたりの思い出として投稿してる人だっているよ、きっと！」"

    show head yukino coat face_right pout
    voice "audio/voice/01/YUK/04/YUK/yuk133.ogg"
    yukino "「自信がないのね……。でも、由比ヶ浜さんのチュロスって案は悪くないんじゃないかしら。定番ではあるけれど、一定数買い求める人がいるから定番と呼ばれるわけだし」"

    show head yui coat face_center pout
    voice "audio/voice/01/YUK/04/YUI/yui107.ogg"
    yui "「だ、だよねだよね！？」"

    hide head
    voice "audio/voice/01/YUK/04/HA/ha091.ogg"
    hachiman "「んじゃま、チュロス売ってる店を探すか」"

    show head yukino coat face_center pout
    voice "audio/voice/01/YUK/04/YUK/yuk134.ogg"
    yukino "「ええ。確か、向こうに1店舗あったはずよ」"

    show head yui coat face_right vhappy
    voice "audio/voice/01/YUK/04/YUI/yui108.ogg"
    yui "「さっすがゆきのん！ それじゃ、早く行こう行こう！」"

    window auto hide
    scene black
    with wipe_right_soft
    pause 1.0
    play sound "audio/sfx/steps/se00_11_group_walking_away_2_ringing.ogg"
    play ambient "audio/sfx/large-group/se05_07l_park_crowd_loop.ogg" loop
    scene bg theme_park_street day
    show yukino coat mid_right pout at kan_ch01_stand(552) zorder 3
    show yui coat mid_center happy at kan_ch01_stand(1368) zorder 2
    with wipe_right_soft
    show head yukino coat face_right pout
    voice "audio/voice/01/YUK/04/YUK/yuk135.ogg"
    yukino "「あそこのお店よ」"

    show yui coat mid_right surprised
    with dissolve
    show head yui coat face_right surprised
    voice "audio/voice/01/YUK/04/YUI/yui109.ogg"
    yui "「うわぁ、すごい行列ができてる……。あれ、もしかしてみんなチュロス目当てなのかな？」"

    hide head
    voice "audio/voice/01/YUK/04/HA/ha092.ogg"
    hachiman "「必ずしもそうとは限らないだろ。人類どれだけチュロス大好きなんだよ……」"

    show yui coat mid_center happy
    with dissolve
    hachiman "（いやでもほんと、なんであんなに並んでるの？ アイドルの握手会か同人誌即売会レベルなんだけど？ 最後尾のプラカードを持ってる人がいるし……）"

    hachiman "（それか聖地巡礼だな。戦術の天才と名高きかのチュロスの地を訪れればご利益が！ 的な。それはチュロスじゃなくてピュロス……）"

    stop ambient
    show yukino coat mid_center stare
    with dissolve
    show head yukino coat face_center stare
    $ kan_face_at(3.8, "yukino mid_left surprised")
    voice "audio/voice/01/YUK/04/YUK/yuk136.ogg"
    show yukino speaking
    yukino "「とにかく並ぶしかないわね。いきましょうか……っ」"
    show yukino -speaking

    hide head
    hachiman "（ん？ 雪ノ下の奴、足を止めてどうし……あぁ、隣にあるパンさんショップね。本当にパンさん大好きだな、こいつ……）"

    show yukino coat mid_left frown
    with dissolve
    show head yukino coat face_left frown
    voice "audio/voice/01/YUK/04/YUK/yuk137.ogg"
    yukino "「…………」"

    show yui coat mid_center vhappy
    with dissolve
    show head yui coat face_center vhappy
    voice "audio/voice/01/YUK/04/YUI/yui110.ogg"
    yui "「…………」"

    show yui coat mid_left happy
    with dissolve
    show head yui coat face_left happy
    voice "audio/voice/01/YUK/04/YUI/yui111.ogg"
    yui "「——いいよ、ゆきのん。行ってきても。あたし、並んどくから」"

    show yukino coat mid_center sad
    with dissolve
    show head yukino coat face_center sad
    voice "audio/voice/01/YUK/04/YUK/yuk138.ogg"
    yukino "「え？ で、でもそれはさすがに……」"

    show head yui coat face_left happy
    $ kan_face_at(2.2, "yui mid_center vhappy")
    voice "audio/voice/01/YUK/04/YUI/yui112.ogg"
    show yui speaking
    yui "「いいからいいから。ヒッキーも、ゆきのんと一緒に行ってきて」"
    show yui -speaking

    hide head
    voice "audio/voice/01/YUK/04/HA/ha093.ogg"
    hachiman "「俺は別に並んでても平気だが……」"

    show yui coat mid_center happy
    with dissolve
    show head yui coat face_center happy
    voice "audio/voice/01/YUK/04/YUI/yui113.ogg"
    yui "「いいのいいの！ 元々チュロスが食べたいって言ったのはあたしだし。それに、ゆきのんひとりで行かせるのもアレだし……」"

    hide head
    voice "audio/voice/01/YUK/04/HA/ha094.ogg"
    hachiman "「どれ？」"

    show yui coat mid_center surprised
    with dissolve
    show head yui coat face_center surprised
    $ kan_face_at(3.9, "yui angry")
    voice "audio/voice/01/YUK/04/YUI/yui114.ogg"
    show yui speaking
    yui "「え、えっと……。あ、そう！ ほっとくと、ずっとお店にいそうだし！」"
    show yui -speaking

    hide head
    voice "audio/voice/01/YUK/04/HA/ha095.ogg"
    hachiman "「なるほど……」"

    show yukino coat mid_center concerned
    with dissolve
    show head yukino coat face_center concerned
    voice "audio/voice/01/YUK/04/YUK/yuk139.ogg"
    yukino "「さすがにそこまでではないのだけれど……」"

    show yui coat mid_center vhappy
    with dissolve
    show head yui coat face_center vhappy
    voice "audio/voice/01/YUK/04/YUI/yui115.ogg"
    yui "「いいからいいから！ チュロスなんてあたしひとりで取材できるし！ そっちのほうが広いし大変だし！ ……だから、ね？」"

    show yui zorder 5
    show expression Solid("#000000a3") as dim zorder 4
    hide head
    "由比ヶ浜がなぜその結論を出したのか、俺にはわからない。"

    "だけど、彼女のその想いを、気遣いを、優しさを。尊重するべきだと思った。"

    hide dim
    show yui zorder 2
    voice "audio/voice/01/YUK/04/HA/ha096.ogg"
    hachiman "「……わかった。行くぞ、雪ノ下」"

    show yukino coat mid_right pout
    with dissolve
    show head yukino coat face_right pout
    voice "audio/voice/01/YUK/04/YUK/yuk140.ogg"
    yukino "「え、えぇ……。ありがとう、由比ヶ浜さん。よろしくね」"

    show head yui coat face_center vhappy
    voice "audio/voice/01/YUK/04/YUI/yui116.ogg"
    yui "「うん！ 楽しんできてね！」"

    window auto hide
    play ambient "audio/sfx/steps/se00_18l_walking_long_1_ringing_loop.ogg" loop
    stop music fadeout 0.4
    hide yukino
    show yui coat mid_center sad
    with dissolve
    show head yui coat face_center sad
    pause 0.8
    stop ambient fadeout 0.5
    voice "audio/voice/01/YUK/04/YUI/yui117.ogg"
    yui "「…………」"

    window auto hide
    stop ambient
    scene black
    with wipe_left_soft
    pause 1.6
    play music "audio/bgm/bgm55_yukino_the_ice_queen_loop.ogg"
    scene bg theme_park_street day
    show yukino coat mid_left frown at kan_ch01_stand(960) zorder 3
    with wipe_left_soft
    show head yukino coat face_left frown
    voice "audio/voice/01/YUK/04/YUK/yuk141.ogg"
    yukino "「……本当によかったのかしら？」"

    hide head
    voice "audio/voice/01/YUK/04/HA/ha097.ogg"
    hachiman "「……まぁ由比ヶ浜なりに気遣ってくれたんだろ、知らんけど」"

    show head yukino coat face_left frown
    voice "audio/voice/01/YUK/04/YUK/yuk142.ogg"
    yukino "「でも由比ヶ浜さんひとりで並ばせるなんて……。比企谷くん、私は大丈夫だから、あなたは……」"

    hide head
    voice "audio/voice/01/YUK/04/HA/ha098.ogg"
    hachiman "「その場合、なんで戻ってきたの？ って由比ヶ浜にどやされて戻ってくるのがオチだろうな」"

    hachiman "（そして今度は雪ノ下が、なんで戻ってきたのかしら？ と俺を送り返すパターン。使えないって理由で部署をたらい回しにされる社畜みたいじゃん、ツラぁ……）"

    voice "audio/voice/01/YUK/04/HA/ha099.ogg"
    hachiman "「まぁその、なんだ……。送り出された以上戻るのも気が引けるし、俺も一緒に行く」"

    show head yukino coat face_left frown
    voice "audio/voice/01/YUK/04/YUK/yuk143.ogg"
    yukino "「だけど……」"

    hide head
    voice "audio/voice/01/YUK/04/HA/ha100.ogg"
    hachiman "「その代わり由比ヶ浜へのお詫びと言っちゃなんだが、何かプレゼントでも買って行ってやればいいんじゃないか？ そうすりゃあいつも喜ぶだろ。たぶん、知らんけど」"

    show yukino coat mid_left pout
    with dissolve
    show head yukino coat face_left pout
    voice "audio/voice/01/YUK/04/YUK/yuk144.ogg"
    yukino "「……そうね。そうしましょうか」"

    window auto hide
    scene black
    with wipe_left_soft
    pause 0.9
    play sound "audio/sfx/doors/se04_302_auto_door_chime.ogg"
    scene bg theme_park_shop day
    with wipe_right_soft
    hide head
    voice "audio/voice/01/YUK/04/HA/ha101.ogg"
    hachiman "「おぉ……」"

    "建物の中は、パンさんの様々なグッズが所狭しと並んでいた。"

    hachiman "（これだけあると、さすがに壮観だな）"

    show yukino coat mid_left stare at kan_ch01_stand(960) zorder 3
    with dissolve
    show head yukino coat face_left stare
    voice "audio/voice/01/YUK/04/YUK/yuk145.ogg"
    yukino "「何をしているの比企谷くん。由比ヶ浜さんを待たせてしまっていることだし、早く見て回りましょう。プレゼントも選ばないといけないのだし」"

    hide head
    voice "audio/voice/01/YUK/04/HA/ha102.ogg"
    hachiman "「お、おぅ……」"

    hachiman "（あなたが早くパンさんグッズを見て回りたいだけじゃないですかね？ 気のせい？）"

    scene bg theme_park_shop day at kan_cam(2, 10, 390)
    with dissolve
    show head yukino coat face_right pout
    voice "audio/voice/01/YUK/04/YUK/yuk146.ogg"
    yukino "「このぬいぐるみ、手触りがとてもいいわね。良い生地を使っているのかしら……。大きさもちょうどいいわ」"

    scene bg theme_park_shop day at kan_cam(2, 950, 300)
    with dissolve
    voice "audio/voice/01/YUK/04/YUK/yuk147.ogg"
    yukino "「実用性を兼ね備えたトートバッグ、スリッパ、タンブラーなんかも捨てがたいわね……」"

    hide head
    hachiman "（珍しくウキウキじゃないですか、雪ノ下さん。これがパンさん効果か？ それともさっき乙女チックな部分を肯定されたから？ どっちもだな、きっと）"

    window auto hide
    pause 0.5
    scene bg theme_park_shop day
    show yukino coat mid_left pout at kan_ch01_stand(960) zorder 3
    with dissolve
    show head yukino coat face_left pout
    voice "audio/voice/01/YUK/04/YUK/yuk148.ogg"
    yukino "「比企谷くん」"

    hide head
    voice "audio/voice/01/YUK/04/HA/ha103.ogg"
    hachiman "「どした？」"

    show head yukino coat face_left pout
    voice "audio/voice/01/YUK/04/YUK/yuk149.ogg"
    yukino "「耳。耳をつけましょう」"

    hide head
    "雪ノ下が指差す先には、子どもや大学生カップルなど、ランドに来てはしゃぐ一部の層に大人気のケモミミカチューシャがあった。"

    scene bg theme_park_shop day at kan_cam(2, 328, 100)
    with dissolve
    "様々なキャラクターのカチューシャが陳列されていたが、雪ノ下は他のキャラものには目もくれず、パンさんモチーフの黒い熊耳を手に取った。"

    hachiman "（もうパンさんが好きなの隠そうともしないな、雪ノ下の奴……。恐るべしパンさんモチーフの熊耳。略してパン耳。牛乳と砂糖入りの卵液を染み込ませて焼くのも美味しいよね……）"

    scene bg theme_park_shop day
    show yukino coat mid_right stare at kan_ch01_stand(960) zorder 3
    with dissolve
    show head yukino coat face_right stare
    voice "audio/voice/01/YUK/04/YUK/yuk150.ogg"
    yukino "「はい、比企谷くんの分」"

    hide head
    voice "audio/voice/01/YUK/04/HA/ha104.ogg"
    hachiman "「えぇ……、自前の耳あるからいいよ……。そんなにたくさん耳あったら聖徳太子になっちゃう……」"

    show yukino coat mid_right frown
    with dissolve
    show head yukino coat face_right frown
    voice "audio/voice/01/YUK/04/YUK/yuk151.ogg"
    yukino "「あなたはそもそも人の話を聞く気がないじゃない……」"

    hide head
    voice "audio/voice/01/YUK/04/HA/ha105.ogg"
    hachiman "「そりゃまぁ……面倒事だったら嫌だし、関わりたくないしな……」"

    voice "audio/voice/01/YUK/04/HA/ha106.ogg"
    hachiman "「それに、こういうところのものってブランド名かなんだか知らんけど、結構良いお値段するしね……？」"

    "宙ぶらりんになっていた値札を摘んでひっくり返してみると、西暦近い数字が記載されていた。"

    hachiman "（えっ、こんな高いの！？ カチューシャひとつで！？ ぼったくりすぎでは？ 夢の国にいる間しか身に着けないんだし、どう考えてもコスパ悪すぎるんだよなぁ……）"

    show yukino coat mid_right pout
    with dissolve
    show head yukino coat face_right pout
    voice "audio/voice/01/YUK/04/YUK/yuk152.ogg"
    yukino "「なんだ、そんなこと。そのくらい出すわよ」"

    hide head
    voice "audio/voice/01/YUK/04/HA/ha107.ogg"
    hachiman "「買う前提で話が進んでる……？ 言葉の裏を読んで？ 仮に買ってもらっても身に着けないから……」"

    show yukino coat mid_right annoyed
    with dissolve
    show head yukino coat face_right annoyed
    voice "audio/voice/01/YUK/04/YUK/yuk153.ogg"
    yukino "「そう……残念ね。テーマパーク感が出ていいと思ったのだけれど……」"

    hide yukino
    with dissolve
    hide head
    "雪ノ下が近くにあった鏡の前に立ってパン耳を装着する。"

    "そして顔を左右に振って、見た目をチェック………………って待て待て。え、待って待って。マジ無理。待って……？ …………………………え、それよくない？"

    hachiman "（……は？ なんなのこいつ、雪ノ下が何着ても似合うのは百も承知だが、それにしても雪ノ下＋ネコミミカチューシャの破壊力やばない？ 可愛いが過ぎるだろ。正直舐めてたわ……）"

    voice "audio/voice/01/YUK/04/HA/ha108.ogg"
    hachiman "「いい、超いい。似合う、マストバイ」"

    show yukino coat mid_right vhappy at kan_ch01_stand(960) zorder 3
    with dissolve
    show head yukino coat face_right vhappy
    voice "audio/voice/01/YUK/04/YUK/yuk154.ogg"
    yukino "「そ、そう？ ……じゃあはい、比企谷くんも……」"

    hide head
    voice "audio/voice/01/YUK/04/HA/ha109.ogg"
    hachiman "「いや、俺はいい。似合わないだろうし」"

    show yukino coat mid_left annoyed
    with dissolve
    show head yukino coat face_left annoyed
    voice "audio/voice/01/YUK/04/YUK/yuk155.ogg"
    yukino "「そんなことないと思うけれど……。あなたがそこまで言うならわかったわ。諦める」"

    hide head
    "ふっと寂しそうな笑みを浮かべる雪ノ下。その表情に幾ばくかの申し訳なさと罪悪感が込み上げてくる。"

    hachiman "（かといって似合わないのは明白だしなぁ……。俺が黒いカチューシャを身に着けたらほら、夢の国に遊びに来たというより、魔の国から来た悪魔感出ちゃう……）"

    hide yukino
    with dissolve
    "などと考えていると、雪ノ下が俺の分を棚に戻していた。そして自分の頭につけていたカチューシャも……って。"

    voice "audio/voice/01/YUK/04/HA/ha110.ogg"
    hachiman "「待て、待ってくれ」"

    show head yukino coat face_right pout
    voice "audio/voice/01/YUK/04/YUK/yuk156.ogg"
    yukino "「何かしら？」"

    hide head
    voice "audio/voice/01/YUK/04/HA/ha111.ogg"
    hachiman "「……………………………………………………その要求を呑もう」"

    show head yukino coat face_right surprised
    voice "audio/voice/01/YUK/04/YUK/yuk157.ogg"
    yukino "「っ！」"

    show yukino coat mid_right stare at kan_ch01_stand(960) zorder 3
    with dissolve
    hide head
    "しゅばっと素早く棚に戻したカチューシャを手に取る雪ノ下。"

    hachiman "（早っ！ 反応速度がエサに飛びつく猫ちゃん並みなんだけど……。どんだけ俺につけてほしいんだよ、似合わねぇよ……。でも雪ノ下が外しちまうのはもったいないんだよなぁ……）"

    show yukino coat near_right pout
    with dissolve
    show head yukino coat face_right pout
    voice "audio/voice/01/YUK/04/YUK/yuk158.ogg"
    yukino "「はい、比企谷くん」"

    hide head
    voice "audio/voice/01/YUK/04/HA/ha112.ogg"
    hachiman "「……ああ」"

    "大人しく白旗を上げて、手渡されたパン耳をそっと頭の上へ。"

    show yukino coat near_center vhappy
    with dissolve
    show head yukino coat face_center vhappy
    voice "audio/voice/01/YUK/04/YUK/yuk159.ogg"
    yukino "「…………」"

    hide head
    "ネコミミカチューシャ姿の俺を見て、雪ノ下が笑顔で満足気に頷く。ぶっちゃけすっごい恥ずかしい……。"

    show head yukino coat face_center vhappy
    voice "audio/voice/01/YUK/04/YUK/yuk160.ogg"
    yukino "「ねぇ、写真撮っていいかしら？」"

    hide head
    voice "audio/voice/01/YUK/04/HA/ha113.ogg"
    hachiman "「えぇ……これ以上ハードル上がんの？ さすがに勘弁してほしいんだけど……」"

    show yukino coat near_right vhappy
    with dissolve
    show head yukino coat face_right vhappy
    voice "audio/voice/01/YUK/04/YUK/yuk161.ogg"
    yukino "「……そうね。どうせ撮るなら由比ヶ浜さんも入れて3人で撮りましょう」"

    hide head
    voice "audio/voice/01/YUK/04/HA/ha114.ogg"
    hachiman "「撮るのは確定なのね……」"

    show yukino coat near_right stare
    with dissolve
    show head yukino coat face_right stare
    voice "audio/voice/01/YUK/04/YUK/yuk162.ogg"
    yukino "「当たり前でしょう？ 一応、取材って名目で来てるんだし」"

    hide head
    voice "audio/voice/01/YUK/04/HA/ha115.ogg"
    hachiman "「……ソウデスネ」"

    show yukino coat mid_left pout
    with dissolve
    show head yukino coat face_left pout
    voice "audio/voice/01/YUK/04/YUK/yuk163.ogg"
    yukino "「それじゃ、由比ヶ浜さんの分も買って戻りましょうか」"

    hide yukino
    with dissolve
    hide head
    "そうして、パン耳3つのお会計を済ませようとレジへ向かった。"

    "しかしその途中——"

    stop ambient
    show head yukino coat face_right stare
    voice "audio/voice/01/YUK/04/YUK/yuk164.ogg"
    yukino "「…………」"

    hide head
    hachiman "（ん？ 雪ノ下の奴、急に立ち止まってどうし…………あぁ）"

    "雪ノ下の視線の先には、ペアリングのショーウインドウが置かれていた。"

    "少女らしい憧れを抱いていることを知っているからだろうか。羨望の眼差しを送る雪ノ下の姿に、自然と口角が上がってしまう。"

    show yukino coat mid_left blush at kan_ch01_stand(960) zorder 3
    with dissolve
    show head yukino coat face_left blush
    voice "audio/voice/01/YUK/04/YUK/yuk165.ogg"
    yukino "「……っ！ い、いきましょうか」"

    play sound "audio/sfx/steps/se00_06_walking_toward_1_ringing.ogg"
    hide yukino
    with dissolve
    hide head
    "俺の視線に気づいた雪ノ下が、すたすたとレジへ向かっていく。"

    voice "audio/voice/01/YUK/04/HA/ha116.ogg"
    hachiman "「お、おぉ……」"

    hachiman "（重いことには変わりないが……なんでだろうな。さっきと比べたらすごく可愛らしく思える）"

    hachiman "（雪ノ下とペアリング、か……。もしかしたらそういう関係もあるかもしれないな……って思うのは、さすがに気持ち悪いだろうか）"

    hachiman "（どんな形であれ、この時間を失いたくねぇな……）"

    "そのためには今回の商工会議所の仕事を完了させて、奉仕部を存続させる必要がある。"

    "あそこは、俺たちの関係を繋ぎ止めておく唯一の場所だから。"

    hachiman "（……取材、頑張るか）"

    scene black
    with dissolve
    "その後、俺たちふたりは会計を済ませ、ちょうどチュロスを購入しようとしていた由比ヶ浜と合流した。"

    play sound "audio/sfx/tech/se03_300_camera_shutter.ogg"
    "パン耳をつけて写真を撮ったのは言うまでもない。"

    "……取材の邪魔になるし、何より恥ずかしいから、すぐ外したけど。"

    window auto hide
    stop music fadeout 1.0
    pause 1.5
    return
