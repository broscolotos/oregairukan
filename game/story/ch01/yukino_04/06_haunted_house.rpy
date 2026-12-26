label ch01_yukino_04_haunted_house:
    scene bg theme_park_street day
    show yukino coat mid_right pout at kan_ch01_stand(552) zorder 3
    show yui coat mid_center happy at kan_ch01_stand(1368) zorder 2
    with dissolve
    voice "audio/voice/01/YUK/04/HA/ha032.ogg"
    hachiman "「ホラーハウスにするか」"

    show yukino coat mid_right annoyed
    with dissolve
    show head yukino coat face_right annoyed
    voice "audio/voice/01/YUK/04/YUK/yuk055.ogg"
    yukino "「……そうね。取材だし。必要、よね……」"

    hide head
    hachiman "（あー……、雪ノ下、こういうお化け関係、苦手だったよな。あとついでに犬とか高いところとか人込みも苦手……。……もしやこいつ、ディスティニーランド、向いてないのでは？）"

    voice "audio/voice/01/YUK/04/HA/ha033.ogg"
    hachiman "「まぁ、別に必須ってことはないだろ。気乗りしないなら他のでも全然……」"

    show yukino coat mid_right blush
    with dissolve
    show head yukino coat face_right blush
    voice "audio/voice/01/YUK/04/YUK/yuk056.ogg"
    yukino "「いいえ、必要よ。さぁ、行きましょうか……」"

    show yui coat mid_left happy
    with dissolve
    show head yui coat face_left happy
    voice "audio/voice/01/YUK/04/YUI/yui040.ogg"
    yui "「おー。ゆきのん、すごいやる気！ いいねー！ いこいこ！」"

    hide head
    hachiman "（やる気って言うか、悲壮な決意って感じだな……）"

    window auto hide
    stop music fadeout 0.4
    scene black
    with wipe_left_soft
    pause 0.0
    play music "audio/bgm/bgm65_giving_up_is_key_loop.ogg"
    scene black
    with wipe_left_soft
    pause 0.6
    "ホラーハウスは、有り体に言えばライド型のお化け屋敷だ。"

    "スタッフの指示に従って、俺たち3人はカートに乗り込む。"

    scene ev horror_house a
    with dissolve
    pause 0.7
    voice "audio/voice/01/YUK/04/YUI/yui041.ogg"
    yui "「ヒッキー、大丈夫？ キツくない？」"

    voice "audio/voice/01/YUK/04/HA/ha034.ogg"
    hachiman "「狭い……」"

    hachiman "（肩とか腕とか足が当たってて、なんか照れくさいというか……落ち着かない……）"

    voice "audio/voice/01/YUK/04/YUK/yuk057.ogg"
    yukino "「3人乗れるアトラクションと言っても、少し窮屈ね……」"

    voice "audio/voice/01/YUK/04/HA/ha035.ogg"
    hachiman "「子どもなら3人乗れますよ〜ってサイズ感だろ、これ……。スタッフの人がふた組に分けようとしてたのも納得だわ」"

    voice "audio/voice/01/YUK/04/YUI/yui042.ogg"
    yui "「でも、ふた組に別れたらヒッキーが可哀想じゃん！」"

    voice "audio/voice/01/YUK/04/YUK/yuk058.ogg"
    yukino "「大丈夫よ、由比ヶ浜さん。比企谷くんが可哀想なのはいつものことだから」"

    voice "audio/voice/01/YUK/04/HA/ha036.ogg"
    hachiman "「フォローになってないんだよなぁ……。まぁひとりには慣れてるけど」"

    voice "audio/voice/01/YUK/04/YUI/yui043.ogg"
    yui "「でも心細くない？ 怖くなっても隣に誰もいないんだよ？」"

    voice "audio/voice/01/YUK/04/HA/ha037.ogg"
    hachiman "「このアトラクションは別に、そこまで怖いもんじゃねぇだろ」"

    voice "audio/voice/01/YUK/04/YUI/yui044.ogg"
    yui "「えぇ……ヒッキー、修学旅行の時、ビビってたじゃん」"

    voice "audio/voice/01/YUK/04/HA/ha038.ogg"
    hachiman "「ここはあのお化け屋敷と毛色が違う。だから平気だ」"

    voice "audio/voice/01/YUK/04/YUI/yui045.ogg"
    yui "「あー、あっちは和風だったもんね。ヒッキー、洋風のは平気なんだ？ ならちょっと頼りになるかも」"

    voice "audio/voice/01/YUK/04/HA/ha039.ogg"
    hachiman "「いや、そういうことじゃなくて、こっちはライド型だから」"

    voice "audio/voice/01/YUK/04/YUI/yui046.ogg"
    yui "「え？」"

    voice "audio/voice/01/YUK/04/HA/ha040.ogg"
    hachiman "「少しの間、目をつぶってるだけだ……それでまたこの場所に戻ってくる……」"

    voice "audio/voice/01/YUK/04/YUI/yui047.ogg"
    yui "「やっぱりダメだった！ まったく頼りにならない！ 取材なんだからちゃんと見なきゃだよ！」"

    voice "audio/voice/01/YUK/04/YUK/yuk059.ogg"
    yukino "「冗談はそれくらいにして……ふたりとも、そろそろ来るわよ」"

    window auto hide
    play sound "audio/sfx/vehicle/se06_308_ride_dark_tunnel.ogg"
    scene ev horror_house b at kan_cam(2, 0, 0)
    with Dissolve(0.15)
    pause 1.7
    scene ev horror_house b
    with dissolve
    voice "audio/voice/01/YUK/04/YUI/yui048.ogg"
    yui "「うわぁっ！？」"

    voice "audio/voice/01/YUK/04/HA/ha041.ogg"
    hachiman "「うおぉっ！？」"

    voice "audio/voice/01/YUK/04/YUI/yui049.ogg"
    yui "「わっ、きゃーっ！」"

    voice "audio/voice/01/YUK/04/HA/ha042.ogg"
    hachiman "「うっ……！」"

    hachiman "（怖ぇ！ しっかり怖ぇ！ あと由比ヶ浜がさっきからうるせぇしこっち寄ってくるし柔らかくていい匂い！）"

    voice "audio/voice/01/YUK/04/YUK/yuk060.ogg"
    yukino "「…………」"

    hachiman "（雪ノ下は大丈夫か？ こいつ、こういうの苦手だし……ん？）"

    voice "audio/voice/01/YUK/04/YUK/yuk061.ogg"
    yukino "「……これはつくりものこれはつくりものこれはつくりもの……っ」"

    hachiman "（あ、ダメだ。めっちゃ言い聞かせてるわ。……ていうか、この囁き声聞いてるほうが怖いんですけど？）"

    play sound "audio/sfx/vehicle/se06_309_ride_rail_rattle.ogg"
    voice "audio/voice/01/YUK/04/YUI/yui050.ogg"
    yui "「わきゃーっ！」"

    voice "audio/voice/01/YUK/04/YUK/yuk062.ogg"
    yukino "「……ぁっ！」"

    play sound "audio/sfx/interactions/se01_305_camera_click.ogg"
    scene black
    with dissolve
    pause 1.0
    voice "audio/voice/01/YUK/04/HA/ha043.ogg"
    hachiman "「あの、雪ノ下……。そんな引っ張らないでくれる？ 袖、伸びちゃうから……」"

    voice "audio/voice/01/YUK/04/YUK/yuk063.ogg"
    yukino "「ひ、比企谷くん……。もう、終わった……？」"

    voice "audio/voice/01/YUK/04/HA/ha044.ogg"
    hachiman "「いや。全然。序盤」"

    window auto hide
    pause 0.6
    scene ev horror_house c
    with ImageDissolve(im.Scale("images/mask/band_horizontal.webp", config.screen_width, config.screen_height), 0.4, 32)
    voice "audio/voice/01/YUK/04/YUK/yuk064.ogg"
    yukino "「……っ！」"

    voice "audio/voice/01/YUK/04/YUK/yuk065.ogg"
    yukino "「…………」"

    hachiman "（あ、ダメだこれ！ スンッ……ってなっちゃった！）"

    voice "audio/voice/01/YUK/04/HA/ha045.ogg"
    hachiman "「安心しろ、大丈夫だ」"

    voice "audio/voice/01/YUK/04/YUK/yuk066.ogg"
    yukino "「比企谷くん……」"

    voice "audio/voice/01/YUK/04/HA/ha046.ogg"
    hachiman "「こういう時は、落ち着いてお経でも唱えとけばいい。なんまいだぶなんまいだぶなんまいだぶなんまいだぶ……」"

    voice "audio/voice/01/YUK/04/YUK/yuk067.ogg"
    yukino "「余計怖いのだけれど……」"

    play sound "audio/sfx/vehicle/se06_308_ride_dark_tunnel.ogg"
    voice "audio/voice/01/YUK/04/YUK/yuk068.ogg"
    yukino "「ひゃ」"

    play sound "audio/sfx/interactions/se01_12_item_hand_over.ogg"
    hachiman "（また袖掴んでくるし……。あの、だから、袖伸びちゃうんだけど……。いろいろ気になって取材どころじゃねぇ……）"

    stop music fadeout 0.5
    scene black
    with Dissolve(0.5)
    pause 1.2
    play music "audio/bgm/bgm08_morning_comes_over_them_loop.ogg"
    scene bg theme_park_street day
    show yukino coat mid_right stare at kan_ch01_stand(552) zorder 3
    show yui coat mid_center surprised at kan_ch01_stand(1368) zorder 2
    with Dissolve(0.5)
    show head yui coat face_center surprised
    voice "audio/voice/01/YUK/04/YUI/yui051.ogg"
    yui "「はぁ〜……怖かったぁ……」"

    show head yukino coat face_right stare
    voice "audio/voice/01/YUK/04/YUK/yuk069.ogg"
    yukino "「ま、まぁ、怖いというよりは、びっくりさせられたというところかしらね」"

    hide head
    hachiman "（あらあらうふふ……。ゆきのんったら強がっちゃって。この期に及んで怖がってたことを認めないのに、こっちがびっくりですよ）"

    show yui coat mid_center happy
    with dissolve
    show head yui coat face_center happy
    voice "audio/voice/01/YUK/04/YUI/yui052.ogg"
    yui "「でも、今回はゆきのんとヒッキーがいてくれたから、怖かったけど楽しかったかも！」"

    show yukino coat mid_right pout
    with dissolve
    show head yukino coat face_right pout
    voice "audio/voice/01/YUK/04/YUK/yuk070.ogg"
    yukino "「そうね……隣に人がいれば、こういうアトラクションも悪くないのかもしれないわね」"

    voice "audio/voice/01/YUK/04/YUK/yuk071.ogg"
    yukino "「それがカップルのような、特別な関係の人たちであれば尚更」"

    show head yui coat face_center happy
    voice "audio/voice/01/YUK/04/YUI/yui053.ogg"
    yui "「だよね！ それになんとか効果でドキドキして、仲が進展するかもしれないし！」"

    show head yukino coat face_right pout
    voice "audio/voice/01/YUK/04/YUK/yuk072.ogg"
    yukino "「吊橋効果のことかしら？」"

    show yui coat mid_center vhappy
    with dissolve
    show head yui coat face_center vhappy
    voice "audio/voice/01/YUK/04/YUI/yui054.ogg"
    yui "「それそれ！」"

    hide head
    hachiman "（実際に吊橋効果が起きるかはわからんが……ふたりで乗る分には、それなりに楽しい時間は過ごせるだろうな）"

    hachiman "（3人だと窮屈でそれどころじゃないが……）"

    show head yukino coat face_right pout
    voice "audio/voice/01/YUK/04/YUK/yuk073.ogg"
    yukino "「では、写真撮影をして、次に行きましょうか」"

    show yui coat mid_center happy
    with dissolve
    hide head
    voice "audio/voice/01/YUK/04/HA/ha047.ogg"
    hachiman "「だな」"

    return
