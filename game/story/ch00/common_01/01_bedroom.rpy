# Hachiman's bedroom: Komachi, the album, the memory of the club.
label ch00_common_01_bedroom:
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

    show head komachi home face_center annoyed
    show komachi mid_center annoyed with dissolve
    voice "audio/voice/00/CMM/01/KO/ko001.ogg"
    komachi "「引越の荷造りの調子はどうかと思って……、全然終わってないじゃん。明日には引越業者さん来るんだよ？」"

    hide head
    voice "audio/voice/00/CMM/01/HA/ha002.ogg"
    hachiman "「それはわかってるんだが……。違うんだ小町」"

    show head komachi home face_left frown
    show komachi mid_left frown with dissolve
    voice "audio/voice/00/CMM/01/KO/ko002.ogg"
    komachi "「何が？」"

    hide head
    voice "audio/voice/00/CMM/01/HA/ha003.ogg"
    hachiman "「ほら、あれだよ。掃除中とかテスト前とかになると、急に昔読んだ本を読み返したくなったり、ゲームしたくなったり、散歩に行きたくなるだろ？」"

    show head komachi home face_left unimpressed
    show komachi mid_left unimpressed with dissolve
    voice "audio/voice/00/CMM/01/KO/ko003.ogg"
    komachi "「気持ちはわかるけど、それはただの現実逃避だよ、お兄ちゃん……。あと、サボってたって自白してるよ」"

    hide head
    voice "audio/voice/00/CMM/01/HA/ha004.ogg"
    hachiman "「サボってたわけじゃない。休憩だ。何事も休息は必要だからな」"

    show head komachi home face_center unimpressed
    show komachi mid_center unimpressed with dissolve
    voice "audio/voice/00/CMM/01/KO/ko004.ogg"
    komachi "「はぁ〜……お兄ちゃん。もうすぐ大学生になるんだし、いい加減その素直に認められないムーブ、治したほうが良いよ。みっともない」"

    hide head
    voice "audio/voice/00/CMM/01/HA/ha005.ogg"
    hachiman "「お、おぅ……。え、辛辣じゃない？」"

    show head komachi home face_center frown
    show komachi mid_center frown with dissolve
    voice "audio/voice/00/CMM/01/KO/ko005.ogg"
    komachi "「お兄ちゃんのためを思って言ってるんだよ。これからひとり暮らしなんだし、今までみたいに小町が近くでフォローしてあげられないからね」"

    show head komachi home face_center happy
    show komachi mid_center happy with dissolve
    voice "audio/voice/00/CMM/01/KO/ko006.ogg"
    komachi "「それに放っておくと自炊するのめんどくさがって、カップラーメンばかりの生活を送ってそうだし……。心配だから時々様子を見に行ってあげる。あっ、今の小町的にポイント高い！」"

    hide head
    voice "audio/voice/00/CMM/01/HA/ha006.ogg"
    hachiman "「高くない高くない。でも通い妻ならぬ通い妹か……。いいな、是非頼む」"

    scene bg hachiman_room night at kan_cam(1.5, 400, 87)
    show komachi home near_left unimpressed
    with dissolve
    show head komachi home face_left unimpressed
    voice "audio/voice/00/CMM/01/KO/ko007.ogg"
    komachi "「………………。はぁ」"

    hide head
    voice "audio/voice/00/CMM/01/HA/ha007.ogg"
    hachiman "「おい、無言やめろ無言。ため息もやめて？ いいじゃない、お兄ちゃんらしいお茶目な冗談じゃない……」"

    scene bg hachiman_room night
    show komachi home mid_center unimpressed
    with dissolve
    show head komachi home face_center unimpressed
    voice "audio/voice/00/CMM/01/KO/ko008.ogg"
    komachi "「まぁもうなんでもいいけど……。で、何読んでたの？」"

    hide head
    voice "audio/voice/00/CMM/01/HA/ha008.ogg"
    hachiman "「ん？ まぁ読んでたっていうか……卒業アルバム見てたんだよ」"

    show head komachi home face_center pout
    show komachi mid_center pout with dissolve
    voice "audio/voice/00/CMM/01/KO/ko009.ogg"
    komachi "「えっ、学校なんてのは社会の縮図だとか言ってひねくれてたあのお兄ちゃんが！？ うぅ、やっとお兄ちゃんにも人の心が芽生えたんだね……！」"

    hide head
    voice "audio/voice/00/CMM/01/HA/ha009.ogg"
    hachiman "「ちょっと？ 今まで人間じゃなかったみたいな言い方やめてもらえる？」"

    show head komachi home face_left happy
    show komachi mid_left happy with dissolve
    voice "audio/voice/00/CMM/01/KO/ko010.ogg"
    komachi "「でもそっか……。お兄ちゃんが珍しく見返すくらいには、良い高校生活だったんだね」"

    stop music fadeout 1.0
    hide head
    voice "audio/voice/00/CMM/01/HA/ha010.ogg"
    hachiman "「…………」"

    play music "audio/bgm/bgm62_savoring_this_joy_loop.ogg"
    scene bg hachiman_room night at kan_cam(2.0, 960, 230) with Dissolve(0.7)
    pause 0.8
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

    scene bg sky night with dissolve
    voice "audio/voice/00/CMM/01/HA/ha011.ogg"
    hachiman "「……まぁ、案外悪くはなかったな」"
    return
