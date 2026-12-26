label ch03_yukino_03:
    window auto hide
    play music "audio/bgm/bgm68_and_so_they_decide_loop.ogg"
    scene bg sky day
    with dissolve
    "あれから、数年の月日が過ぎた。"

    "高校卒業後、俺たちは大学へ進学したり就職したりと、それぞれの人生を歩んだ。"

    "高校時代は奉仕部の活動もあり、それなりに人と交流することもあったが、大学では講義で顔見知りになる奴がいる程度で、深く付き合うような奴とは出会わなかった。"

    "まぁ高校時代が異常だっただけで、本来の俺からすればこっちが通常通りではある。"

    "とはいえ、人と関わる機会はまったくのゼロにはならず、由比ヶ浜や戸塚、材木座、あとは一色なんかからはたまに連絡が来ていた。生存確認も兼ねてたんだろうな、きっと。"

    "雪ノ下とは、公私ともに会う機会が増えた。"

    "ふたりで出かけることもあれば、雪ノ下家のイベントや、手伝いなんかにも駆り出されたりと……。"

    "おかげで自治体のお偉いさんと顔見知りになったり、陽乃さんからは将来どうするのか聞かれたりと、辟易したものだ。"

    "そんなこんなで慌ただしい日常を過ごしているうちに、あっという間に大学も卒業し……。そして——"

    scene bg wedding_chapel day
    with dissolve
    "俺は真っ白なタキシードに身を包んだ自分の姿を、鏡で何度も見返していた。"

    voice "audio/voice/03/YUK/03/HA/ha000.ogg"
    hachiman "「……すげぇ、違和感しかない」"

    hachiman "（にしても、まさか俺が本当に結婚するとはな……夢じゃないよね？ これ、現実だよね？）"

    hachiman "（というか、今日までの準備期間が夢だったら、相当な悪夢だ……。超激務だったからな……）"

    voice "audio/voice/03/YUK/03/HA/ha001.ogg"
    hachiman "「……行くか」"

    play sound "audio/sfx/steps/se00_34_walking_long_2.ogg"
    window auto hide
    pause 1.0
    scene #242424
    with wipe_left_soft
    voice "audio/voice/03/YUK/03/HA/ha002.ogg"
    hachiman "「……ふぅ」"

    play sound "audio/sfx/doors/se04_13_door_knock.ogg"
    scene expression "#242424"
    with dissolve
    show head yukino wedding_dress face_left pout
    voice "audio/voice/03/YUK/03/YUK/yuk000.ogg"
    yukino "「はい」"

    hide head
    voice "audio/voice/03/YUK/03/HA/ha003.ogg"
    hachiman "「俺だ……入るぞ」"

    show head yukino wedding_dress face_left pout
    voice "audio/voice/03/YUK/03/YUK/yuk001.ogg"
    yukino "「……どうぞ」"

    window auto hide
    pause 0.7
    scene bg wedding_room day
    show yukino wedding_dress mid_left pout at kan_ch01_stand(960) zorder 3
    with dissolve
    hide head
    "純白の衣装を身に纏った彼女を見て、思わず息を呑む。"

    hachiman "（これは……やっぱり夢なんじゃないか……）"

    show yukino wedding_dress mid_left vhappy
    with dissolve
    show head yukino wedding_dress face_left vhappy
    voice "audio/voice/03/YUK/03/YUK/yuk002.ogg"
    yukino "「……何をぼーっとしているの」"

    show yukino wedding_dress mid_center pout
    with dissolve
    show head yukino wedding_dress face_center pout
    voice "audio/voice/03/YUK/03/YUK/yuk003.ogg"
    yukino "「ドレス選びの時にも1度見ているはずだけれど、改めて聞くわね。感想は？」"

    hide head
    voice "audio/voice/03/YUK/03/HA/ha004.ogg"
    hachiman "「あぁ……すまん、そうだな……」"

    voice "audio/voice/03/YUK/03/HA/ha005.ogg"
    hachiman "「綺麗だ。つい見惚れちまった」"

    show yukino wedding_dress mid_center vhappy
    with dissolve
    show head yukino wedding_dress face_center vhappy
    voice "audio/voice/03/YUK/03/YUK/yuk004.ogg"
    yukino "「ふふっ、ありがとう」"

    show yukino wedding_dress mid_right pout
    with dissolve
    show head yukino wedding_dress face_right pout
    voice "audio/voice/03/YUK/03/YUK/yuk005.ogg"
    yukino "「けれどそれ、ドレス選びの時にも言っていたわ。もう少し違う言葉があっても良いと思うのだけれど」"

    hide head
    voice "audio/voice/03/YUK/03/HA/ha006.ogg"
    hachiman "「素直な言葉として受け取っといてくれ。あんまベラベラ喋りすぎても、おべんちゃらに聞こえるだろ」"

    show yukino wedding_dress mid_right frown
    with dissolve
    show head yukino wedding_dress face_right frown
    voice "audio/voice/03/YUK/03/YUK/yuk006.ogg"
    yukino "「そんなことないのに」"

    show yukino wedding_dress mid_center pout
    with dissolve
    show head yukino wedding_dress face_center pout
    voice "audio/voice/03/YUK/03/YUK/yuk007.ogg"
    yukino "「それにしてもあなたのタキシードもやっぱり素敵ね」"

    voice "audio/voice/03/YUK/03/YUK/yuk008.ogg"
    yukino "「仕立てがまず良いし襟回りは特に洒落ててボタンとチーフも高級感があるわ。革靴もピカピカで全体が締まって見える。いいタキシードを選んだわね」"

    hide head
    voice "audio/voice/03/YUK/03/HA/ha007.ogg"
    hachiman "「中身。中身にも触れて？ それに、ベラベラしゃべるからおべんちゃらに聞こえちゃうでしょ？」"

    show yukino wedding_dress mid_center vhappy
    with dissolve
    show head yukino wedding_dress face_center vhappy
    voice "audio/voice/03/YUK/03/YUK/yuk009.ogg"
    yukino "「冗談よ」"

    hide head
    voice "audio/voice/03/YUK/03/HA/ha008.ogg"
    hachiman "「ほんとに冗談？ いや、ぶっちゃけ自分でも似合ってる気がしないんだが……。着せられてる感ハンパなくない？ 大丈夫？ 新郎の入場の瞬間、笑いが起きるんじゃないこれ？」"

    show yukino wedding_dress mid_left pout
    with dissolve
    show head yukino wedding_dress face_left pout
    voice "audio/voice/03/YUK/03/YUK/yuk010.ogg"
    yukino "「でしょうね」"

    hide head
    voice "audio/voice/03/YUK/03/HA/ha009.ogg"
    hachiman "「でしょうね？」"

    show head yukino wedding_dress face_left pout
    voice "audio/voice/03/YUK/03/YUK/yuk011.ogg"
    yukino "「登場していきなり笑いが取れるなんてなかなかできることじゃないわ」"

    hide head
    voice "audio/voice/03/YUK/03/HA/ha010.ogg"
    hachiman "「ただの出オチなんだよなぁ……。そういう場合、大抵後半で失速するんだけど？」"

    show yukino wedding_dress mid_left vhappy
    with dissolve
    show head yukino wedding_dress face_left vhappy
    voice "audio/voice/03/YUK/03/YUK/yuk012.ogg"
    yukino "「大丈夫よ。……その素敵なタキシード、あなたにとてもよく似合っている」"

    hide head
    voice "audio/voice/03/YUK/03/HA/ha011.ogg"
    hachiman "「そうか？」"

    show head yukino wedding_dress face_left vhappy
    voice "audio/voice/03/YUK/03/YUK/yuk013.ogg"
    yukino "「ええ。だってあなたが部屋に入ってきた瞬間、私も思わず見惚れたもの」"

    hide head
    voice "audio/voice/03/YUK/03/HA/ha012.ogg"
    hachiman "「……そうか。なら、自信持つか」"

    show head yukino wedding_dress face_left vhappy
    voice "audio/voice/03/YUK/03/YUK/yuk014.ogg"
    yukino "「ふふっ。ええ、そうしなさい」"

    show yukino wedding_dress mid_right pout
    with dissolve
    show head yukino wedding_dress face_right pout
    voice "audio/voice/03/YUK/03/YUK/yuk015.ogg"
    yukino "「そろそろ、両家集合の時間ね……」"

    hide head
    voice "audio/voice/03/YUK/03/HA/ha013.ogg"
    hachiman "「あぁ、さっき小町からも連絡あったわ。今向かってるって」"

    show head yukino wedding_dress face_right pout
    voice "audio/voice/03/YUK/03/YUK/yuk016.ogg"
    yukino "「私も、先ほど姉さんから連絡が来てたわ」"

    hide head
    voice "audio/voice/03/YUK/03/HA/ha014.ogg"
    hachiman "「いよいよ始まるのか……ふぅ」"

    show yukino wedding_dress mid_right surprised
    with dissolve
    show head yukino wedding_dress face_right surprised
    voice "audio/voice/03/YUK/03/YUK/yuk017.ogg"
    yukino "「あら珍しい。緊張しているの？」"

    hide head
    voice "audio/voice/03/YUK/03/HA/ha015.ogg"
    hachiman "「あぁ、まぁさすがにな。雪ノ下一族の前であれこれやるわけだし……」"

    show yukino wedding_dress mid_right frown
    with dissolve
    show head yukino wedding_dress face_right frown
    voice "audio/voice/03/YUK/03/YUK/yuk018.ogg"
    yukino "「何度も会っているのに、なかなか慣れないものね」"

    hide head
    voice "audio/voice/03/YUK/03/HA/ha016.ogg"
    hachiman "「底が知れないからな……。会う度に親近感よりも畏怖が募る」"

    show yukino wedding_dress mid_right pout
    with dissolve
    show head yukino wedding_dress face_right pout
    voice "audio/voice/03/YUK/03/YUK/yuk019.ogg"
    yukino "「あなたはそう思っているようだけれど、父さんも母さんも、あなたのことを結構気に入っているわよ？ 結婚式もすごく楽しみにしていたもの」"

    hide head
    voice "audio/voice/03/YUK/03/HA/ha017.ogg"
    hachiman "「それが怖いんだよなぁ……。今日の式の内容も、くまなくチェックされるんだろうなぁ……」"

    show head yukino wedding_dress face_right pout
    voice "audio/voice/03/YUK/03/YUK/yuk020.ogg"
    yukino "「大丈夫でしょう。あなたと私が、熟考に熟考を重ねて作り上げたのだから」"

    hide head
    voice "audio/voice/03/YUK/03/HA/ha018.ogg"
    hachiman "「……まぁ、そうだな。なかなかの大仕事だったわ」"

    "大変とは聞いていたが、結婚式の準備というのは本当にやることが山積みで、目が回るような忙しさだった。"

    "だからこそだろう。"

    hachiman "（……なんつーか、あれだな。奉仕部時代のドタバタを思い出させられたな……）"

    "愚痴や文句を言い合ったり、たまにすれ違ったり衝突したり、楽しいばかりではなかった日々も、今になって振り返れば懐かしい。"

    "そしてそんな郷愁を感じたのは、俺だけではなかったようだ。"

    show yukino wedding_dress mid_right vhappy
    with dissolve
    show head yukino wedding_dress face_right vhappy
    voice "audio/voice/03/YUK/03/YUK/yuk021.ogg"
    yukino "「私はこの準備期間、奉仕部での活動を思い出して、なんだか懐かしい気持ちになれたわ」"

    hide head
    voice "audio/voice/03/YUK/03/HA/ha019.ogg"
    hachiman "「あ」"

    show yukino wedding_dress mid_right pout
    with dissolve
    show head yukino wedding_dress face_right pout
    voice "audio/voice/03/YUK/03/YUK/yuk022.ogg"
    yukino "「……？ どうしたの？」"

    hide head
    voice "audio/voice/03/YUK/03/HA/ha020.ogg"
    hachiman "「いや、俺もちょうど同じことを考えててな。少し……驚いた」"

    show yukino wedding_dress mid_right vhappy
    with dissolve
    show head yukino wedding_dress face_right vhappy
    voice "audio/voice/03/YUK/03/YUK/yuk023.ogg"
    yukino "「そう。あなたもだったのね」"

    hide head
    voice "audio/voice/03/YUK/03/HA/ha021.ogg"
    hachiman "「ああ。でも、そうだよな。この式の準備も、高校の奴らにずいぶん手伝ってもらったしな」"

    show head yukino wedding_dress face_right vhappy
    voice "audio/voice/03/YUK/03/YUK/yuk024.ogg"
    yukino "「ええ、本当に……」"

    voice "audio/voice/03/YUK/03/YUK/yuk025.ogg"
    yukino "「手伝ってくれたみんなのためにも、素敵な結婚式にしなくてはね」"

    hide head
    voice "audio/voice/03/YUK/03/HA/ha022.ogg"
    hachiman "「……だな」"

    voice "audio/voice/03/YUK/03/HA/ha023.ogg"
    hachiman "「まぁ、となると、お前に言っとかなきゃならんことがある」"

    show yukino wedding_dress mid_right pout
    with dissolve
    show head yukino wedding_dress face_right pout
    voice "audio/voice/03/YUK/03/YUK/yuk026.ogg"
    yukino "「……？ 何かしら？ 関白宣言？」"

    hide head
    voice "audio/voice/03/YUK/03/HA/ha024.ogg"
    hachiman "「似たようなもんだ。言っておきたいことがわんさかある」"

    show head yukino wedding_dress face_right pout
    voice "audio/voice/03/YUK/03/YUK/yuk027.ogg"
    yukino "「それは意外。では、聞きましょうか」"

    show yukino wedding_dress near_right pout
    with dissolve
    hide head
    "俺は、勝気に微笑む花嫁に歩み寄り、まっすぐに目を見て告げる。"

    voice "audio/voice/03/YUK/03/HA/ha025.ogg"
    hachiman "「俺と結婚してくれてありがとな、雪乃。一生大切にする」"

    voice "audio/voice/03/YUK/03/HA/ha026.ogg"
    hachiman "「愛してる」"

    play music "audio/bgm/bgm69_our_tomorrow_loop.ogg"
    scene ev yukino_wedding_kiss a
    with dissolve
    "そして純白のドレスに包まれたその細い体を、強く抱き締めた。"

    voice "audio/voice/03/YUK/03/YUK/yuk028.ogg"
    yukino "「……っ！」"

    voice "audio/voice/03/YUK/03/YUK/yuk029.ogg"
    yukino "「な、なに、急に、改まって……」"

    voice "audio/voice/03/YUK/03/HA/ha027.ogg"
    hachiman "「は？ なんでこいつ今更照れてんの？ 一生可愛いなこいつ。一生一緒にいられる自信しかない。なんか久しぶりの反応だわ。付き合いたての頃を思い出すわ」"

    voice "audio/voice/03/YUK/03/YUK/yuk030.ogg"
    yukino "「ばか……。照れもするでしょ……。さすがに、そんなこと、不意に言われたら……」"

    "雪乃はむず痒そうに身を捩らせるが、その仕草がまた愛おしくて、俺はなお腕に力を込める。"

    voice "audio/voice/03/YUK/03/HA/ha028.ogg"
    hachiman "「まぁなんだ。これから結婚式で、誓いの言葉とか言わされるわけじゃん？」"

    voice "audio/voice/03/YUK/03/YUK/yuk031.ogg"
    yukino "「……それがどうしたの？」"

    voice "audio/voice/03/YUK/03/HA/ha029a.ogg"
    hachiman "「や、そういう儀式を人前で執り行うこと自体に異論はないんだが……」"

    voice "audio/voice/03/YUK/03/HA/ha029b.ogg"
    hachiman "「ただそこで口にする言葉って、定型句というか、ある種のデモンストレーションなわけだろ？ そこがどうにも引っかかってな」"

    voice "audio/voice/03/YUK/03/HA/ha030.ogg"
    hachiman "「だからデモンストレーションでもなんでもない本音っつーか、自分の言葉を、ちゃんと伝えておきたかった」"

    voice "audio/voice/03/YUK/03/YUK/yuk032.ogg"
    yukino "「……そういうこと。あなたらしいわね」"

    voice "audio/voice/03/YUK/03/YUK/yuk033.ogg"
    yukino "「ひねくれていて、バカ正直な、あなたらしい……」"

    voice "audio/voice/03/YUK/03/YUK/yuk034.ogg"
    yukino "「けれど、だとしたらひとつ、大事なことを忘れているわよ」"

    voice "audio/voice/03/YUK/03/HA/ha031.ogg"
    hachiman "「……ん？ え、なに？」"

    "俺は腕の中の雪乃を覗き込む。"

    scene ev yukino_wedding_kiss b
    with dissolve
    "雪乃は俺を見上げて微笑んだ。"

    voice "audio/voice/03/YUK/03/YUK/yuk035.ogg"
    yukino "「誓いのキス」"

    voice "audio/voice/03/YUK/03/HA/ha032.ogg"
    hachiman "「……あぁ」"

    "確かに、うっかりしていた。"

    scene ev yukino_wedding_kiss c
    with dissolve
    "俺たちは互いに身体を引き寄せ合い、口づけを交わした。"

    scene black
    with Dissolve(0.7)
    play sound "audio/sfx/doors/se04_13_door_knock.ogg"
    pause 1.6
    scene bg wedding_room day
    show yukino wedding_dress near_left pout at kan_ch01_stand(960) zorder 3
    with Dissolve(0.7)
    "部屋の扉がノックされ、式場スタッフから声をかけられる。"

    voice "audio/voice/03/YUK/03/HA/ha033.ogg"
    hachiman "「お、時間みたいだな」"

    show head yukino wedding_dress face_left pout
    voice "audio/voice/03/YUK/03/YUK/yuk036.ogg"
    yukino "「忘れ物はない？」"

    hide head
    voice "audio/voice/03/YUK/03/HA/ha034.ogg"
    hachiman "「ああ、大丈夫だ。そっちは？」"

    show head yukino wedding_dress face_left pout
    voice "audio/voice/03/YUK/03/YUK/yuk037.ogg"
    yukino "「抜かりないわ」"

    hide head
    voice "audio/voice/03/YUK/03/HA/ha035.ogg"
    hachiman "「よし」"

    voice "audio/voice/03/YUK/03/HA/ha036.ogg"
    hachiman "「そんじゃま、ひと働きしてくるか」"

    show yukino wedding_dress near_left vhappy
    with dissolve
    show head yukino wedding_dress face_left vhappy
    voice "audio/voice/03/YUK/03/YUK/yuk038.ogg"
    yukino "「ふふっ。ええ、最高の1日にしましょうね。八幡」"

    hide head
    "かくして、人生一の晴れ舞台が幕を開ける——。"

    scene black
    with Dissolve(0.6)
    pause 0.6
    scene bg sky day
    with Dissolve(0.6)
    "『青春とは嘘であり。悪である。』"

    "昔、どっかの誰かが書いた作文の1文だ。"

    "ふと思い出してしまって、超恥ずかしくなってしまうし、今すぐ枕に顔を埋めて騒ぎたい気持ちになる。"

    "ただ、今考えてみると、俺の青春は間違っている部分は多々あれど、嘘ではなかったし、言うほど悪ではなかったのではないか……と、思う。"

    "少なくとも、俺はそんな青春の日々の中で《本物》と呼べるもの、その答えの一部を見つけられたのだから。"

    play sound "audio/sfx/interactions/se01_307_page_flip_flutter.ogg"
    window auto hide
    pause 1.2
    scene bg wedding_chapel day
    with dissolve
    "オルガンと拍手が鳴り響く中、彼女が父親とふたりで、バージンロードを歩いてくる。"

    "こちらに頭を下げる義理の父に頷き返すと、俺は彼女の手を取った。"

    scene ev yukino_wedding_pose a
    with dissolve
    voice "audio/voice/03/YUK/03/MX/mx000.ogg"
    "ふたり" "「……」\n「……」"

    scene ev yukino_wedding_pose b
    with dissolve
    "ふたりで見つめ合った後、並び立って会場を見渡す。"

    "そこには、青春時代の顔ぶれが揃っていた。"

    voice "audio/voice/03/YUK/03/SAI/sai000.ogg"
    saika "「おめでとう！」"

    voice "audio/voice/03/YUK/03/SIZ/siz000.ogg"
    hiratsuka "「……おめでとうふたりとも」"

    voice "audio/voice/03/YUK/03/KO/ko000.ogg"
    komachi "「おめでとう！ お兄ちゃん！」"

    voice "audio/voice/03/YUK/03/HAR/har000.ogg"
    haruno "「おめでとう！ 雪乃ちゃん！」"

    voice "audio/voice/03/YUK/03/IR/ir000.ogg"
    iroha "「おめでとうございます！」"

    "誰も彼も、俺たちの人生にとって、かけがいのない人たちだ。"

    voice "audio/voice/03/YUK/03/YUI/yui000.ogg"
    yui "「ゆきのん！ ヒッキー！ おめでとう！ 本当の本当に、おめでとう！」"

    play music "audio/bgm/bgm69_our_tomorrow_loop.ogg"
    scene ev yukino_wedding_pose c
    with dissolve
    "1歩、1歩と進んで。離れて……踏み込んで……想いを伝え合って。"

    "そしてふたりで歩くようになった、その果てで……。"

    "今日、俺たちは、ひとつのゴールへと辿りつくのだった。"

    window auto hide
    pause 3.5
    scene white
    with Dissolve(1.7)
    stop music fadeout 2.0
    pause 1.0
    return
