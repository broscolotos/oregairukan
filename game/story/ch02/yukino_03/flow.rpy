label ch02_yukino_03:
    window auto hide
    play music "audio/bgm/bgm29_service_club_awaits_requests_loop.ogg"
    scene bg clubroom evening
    with dissolve
    "雪ノ下と作業を分担するようになってから数日が経った。"

    play sound "audio/sfx/doors/se04_308_club_door_open_quick.ogg"
    show yui school_uniform mid_center happy at kan_ch01_stand(960) zorder 3
    with dissolve
    show head yui school_uniform face_center happy
    voice "audio/voice/02/YUK/03/YUI/yui000.ogg"
    yui "「ヒッキー、吹奏楽部の先生から当日の動きについてオッケーもらってきた！」"

    hide head
    voice "audio/voice/02/YUK/03/HA/ha000.ogg"
    hachiman "「おぅ、サンキュー。とりあえずこれでスケジュールは問題なさそうだな」"

    voice "audio/voice/02/YUK/03/HA/ha001.ogg"
    hachiman "「あとは商工会議所にメールを送ればひと段落か……」"

    show head yui school_uniform face_center happy
    voice "audio/voice/02/YUK/03/YUI/yui001.ogg"
    yui "「だね。今日中にやっておいたほうがいい作業ってまだ他にある？」"

    hide head
    voice "audio/voice/02/YUK/03/HA/ha002.ogg"
    hachiman "「いや、ないはず……あ、由比ヶ浜、ついでに確認してくれって頼んだ、楽器を置くスペースについてはどうなった？」"

    show yui school_uniform mid_center surprised
    with dissolve
    show head yui school_uniform face_center surprised
    voice "audio/voice/02/YUK/03/YUI/yui002.ogg"
    yui "「あぁああっ！？ やばっ、忘れてた！」"

    hide head
    voice "audio/voice/02/YUK/03/HA/ha003.ogg"
    hachiman "「おい……」"

    show yui school_uniform mid_right surprised
    with dissolve
    show head yui school_uniform face_right surprised
    voice "audio/voice/02/YUK/03/YUI/yui003.ogg"
    yui "「ご、ごめんヒッキー！ すぐ聞いてくる！」"

    hide head
    voice "audio/voice/02/YUK/03/HA/ha004.ogg"
    hachiman "「あぁ、悪いが頼んだ」"

    window hide
    hide head
    play sound "audio/sfx/steps/se00_00_running_away_1.ogg"
    hide yui
    with dissolve
    play ambient "audio/sfx/doors/se04_307_club_door_open.ogg" noloop
    pause 2.0
    hide yui
    with dissolve
    hachiman "（由比ヶ浜が戻ってくるまでに俺は俺で他の作業やっておくか。できること……できること……）"

    hachiman "（……ないんだよなぁ、これが）"

    "タスクの管理や外部への連絡などの事務作業は俺の担当。"

    "確認作業や交渉など対人コミュニケーションは由比ヶ浜の担当。"

    "そう分担することで、演奏会の準備は滞りなく進んでいる。"

    stop music fadeout 0.4
    hachiman "（問題があるとすれば……）"

    play sound "audio/sfx/interactions/se01_304_keyboard_typing.ogg"
    show head yukino school_uniform face_right stare
    voice "audio/voice/02/YUK/03/YUK/yuk000.ogg"
    yukino "「…………」"

    hide head
    hachiman "（雪ノ下のほう、か……）"

    "ここ数日様子を窺ってみたが、小冊子の進捗は芳しくないように思える。"

    hachiman "（ずっと眉間にしわ寄ってるし、顔色も悪そうだ。どう見ても家に仕事を持ち帰ってるだろ……）"

    stop sound
    play music "audio/bgm/bgm55_yukino_the_ice_queen_loop.ogg"
    scene bg clubroom evening at kan_cam(1.5, 320, 113.3)
    show yukino school_uniform mid_right stare at kan_ch01_stand(960) zorder 3
    with dissolve
    show head yukino school_uniform face_right stare
    voice "audio/voice/02/YUK/03/YUK/yuk001.ogg"
    yukino "「……何かしら？ さっきからこちらを気にしているようだけれど」"

    show yukino school_uniform mid_right pout
    with dissolve
    show head yukino school_uniform face_right pout
    voice "audio/voice/02/YUK/03/YUK/yuk002.ogg"
    yukino "「あ、タイピング音が気になった？ だったらごめんなさい……図書室は静かだと思うわよ」"

    hide head
    voice "audio/voice/02/YUK/03/HA/ha005.ogg"
    hachiman "「あ、俺に出て行かせようとするんだ……。つーか違ぇし。別にタイピング音が気になってるわけじゃねぇ」"

    show yukino school_uniform mid_center happy
    with dissolve
    show head yukino school_uniform face_center happy
    voice "audio/voice/02/YUK/03/YUK/yuk003.ogg"
    yukino "「そう。けど、だったらそんなにジロジロ見ないでもらえる？ あまりいい気分ではないわ。肌が荒れそうというか、染みができそうというか……」"

    hide head
    voice "audio/voice/02/YUK/03/HA/ha006.ogg"
    hachiman "「人の視線を紫外線みたいに言うなよ……」"

    voice "audio/voice/02/YUK/03/HA/ha007.ogg"
    hachiman "「そもそも俺の視線に気づくってことは、そっちも俺に視線を寄越してるってことだろ。ならお互い様じゃねぇか」"

    show yukino school_uniform mid_right stare
    with dissolve
    show head yukino school_uniform face_right stare
    voice "audio/voice/02/YUK/03/YUK/yuk004.ogg"
    yukino "「そんなことはないわ。わざわざあなたのほうを見なくとも、なんとなくわかるものよ。私、昔から目立ってたから、人の視線や注目に敏感なの」"

    hide head
    voice "audio/voice/02/YUK/03/HA/ha008.ogg"
    hachiman "「……なるほど。それ、冗談とかじゃなくてマジなんだろうな、お前の場合」"

    show yukino school_uniform mid_right happy
    with dissolve
    show head yukino school_uniform face_right happy
    voice "audio/voice/02/YUK/03/YUK/yuk005.ogg"
    yukino "「ええ、もちろん。煩わしく思うことが何度もあったわ」"

    hide head
    voice "audio/voice/02/YUK/03/HA/ha009.ogg"
    hachiman "「だろうな」"

    show yukino school_uniform mid_right pout
    with dissolve
    show head yukino school_uniform face_right pout
    voice "audio/voice/02/YUK/03/YUK/yuk006.ogg"
    yukino "「とはいえ悪いことばかりでもなかったけれど」"

    show yukino school_uniform mid_center vhappy
    with dissolve
    show head yukino school_uniform face_center vhappy
    voice "audio/voice/02/YUK/03/YUK/yuk007.ogg"
    yukino "「おかげさまでこの通り、綺麗に育ったもの、私」"

    hide head
    voice "audio/voice/02/YUK/03/HA/ha010.ogg"
    hachiman "「……は？」"

    show head yukino school_uniform face_center vhappy
    voice "audio/voice/02/YUK/03/YUK/yuk008.ogg"
    yukino "「女性は見られて綺麗になるものだそうだから」"

    hide head
    voice "audio/voice/02/YUK/03/HA/ha011.ogg"
    hachiman "「おー、至言……。お前じゃなきゃ言えないな……」"

    show yukino school_uniform mid_right pout
    with dissolve
    show head yukino school_uniform face_right pout
    voice "audio/voice/02/YUK/03/YUK/yuk009.ogg"
    yukino "「この容姿を否定したら、逆に嫌味でしょう？」"

    hide head
    voice "audio/voice/02/YUK/03/HA/ha012.ogg"
    hachiman "「違いない」"

    "思わず笑みがこぼれる。"

    show yukino school_uniform near_right pout zorder 2
    with dissolve
    "雪ノ下の言葉を、俺は傲慢だとは思わない。逞しさと高潔さの結晶だ。"

    "だから、改めて思う。"

    hachiman "（……そういうとこが、いいんだよな……）"

    hachiman "（こんなやりとりなら、一生やってもいいくらいだ）"

    "——このまま、剣呑に、安穏に、過ごしていけるならば。"

    "けれど、それが叶わないことを知っている。"

    "この時間には限りがあり、この空間はいずれ失われ、この関係さえも泡沫。"

    "奉仕部がなくなるかもしれないと聞いた時に予感はあった。"

    "彼女のすげない距離感に接した時に痛感した。"

    "俺たちの関係性に確かなことなど何ひとつなく、互いを繋ぐものはか細く朧気。"

    "だから、それを保とうとするならば、俺は踏み込まねばならないのだろう。"

    show yukino school_uniform mid_right unimpressed zorder 3
    with dissolve
    show head yukino school_uniform face_right unimpressed
    voice "audio/voice/02/YUK/03/YUK/yuk010.ogg"
    yukino "「……。ともかく、あまりジロジロ見られると気が散るわ」"

    hide head
    voice "audio/voice/02/YUK/03/HA/ha013.ogg"
    hachiman "「あ、ああ。……だな。悪い」"

    "だから、半歩。"

    "今をもう少しだけ続けるために。"

    "もう半歩だけ、踏み込む。"

    voice "audio/voice/02/YUK/03/HA/ha014.ogg"
    hachiman "「ただまぁちょっと、気になることがあってな」"

    show yukino school_uniform mid_right pout
    with dissolve
    show head yukino school_uniform face_right pout
    voice "audio/voice/02/YUK/03/YUK/yuk011.ogg"
    yukino "「……何かしら」"

    hide head
    voice "audio/voice/02/YUK/03/HA/ha015.ogg"
    hachiman "「いやな、バレンタインフェスの役割分担の話なんだが……小冊子を雪ノ下ひとりに任せるのはやっぱ負担が大きい気がしてな……」"

    show yukino school_uniform mid_right happy
    with dissolve
    show head yukino school_uniform face_right happy
    voice "audio/voice/02/YUK/03/YUK/yuk012.ogg"
    yukino "「…………」"

    show yukino school_uniform mid_right pout
    with dissolve
    show head yukino school_uniform face_right pout
    voice "audio/voice/02/YUK/03/YUK/yuk013.ogg"
    yukino "「……そんなことないわ。平気」"

    hide head
    voice "audio/voice/02/YUK/03/HA/ha016.ogg"
    hachiman "「平気そうに見えないから言ってる」"

    "雪ノ下の様子を見る限り、作業量に対して時間も人手も足りているようには思えない。"

    "雪ノ下ひとりで期日までに小冊子を完成させられるかどうか、怪しい雲行きだ。"

    voice "audio/voice/02/YUK/03/HA/ha017.ogg"
    hachiman "「なぁ……俺が手伝ってもいいか」"

    show yukino school_uniform mid_right stare
    with dissolve
    show head yukino school_uniform face_right stare
    voice "audio/voice/02/YUK/03/YUK/yuk014.ogg"
    yukino "「……1度決めたことよ。あなたも納得したと思っていたけれど」"

    hide head
    voice "audio/voice/02/YUK/03/HA/ha018.ogg"
    hachiman "「進捗に滞りが出てんなら、作業体制の見直しは当然だ。幸い、俺らの班は順調にタスクも消化できてるし、余裕がある」"

    show head yukino school_uniform face_right stare
    voice "audio/voice/02/YUK/03/YUK/yuk015.ogg"
    yukino "「それは見積もりが甘いのではないかしら。今は順調に進んでいるからといって、この先もそのままとは限らない。本番が近づけば慌ただしくなるだろうし……」"

    hide head
    voice "audio/voice/02/YUK/03/HA/ha019.ogg"
    hachiman "「そうは言っても、現在進行形で遅れているタスクを放置したら、取り返しがつかなくなるだろ」"

    show head yukino school_uniform face_right stare
    voice "audio/voice/02/YUK/03/YUK/yuk016.ogg"
    yukino "「忙しいのは入稿までだから、心配は無用よ」"

    hide head
    voice "audio/voice/02/YUK/03/HA/ha020.ogg"
    hachiman "「…………」"

    "その頑なな態度に、押し切られそうになる。"

    "確かに、雪ノ下ならひとりでも完成させるかもしれない。"

    "しかしそれは可能性の話でしかなく、確実性に乏しい。"

    "加えて、例えば雪ノ下に不測の事態が起きた場合、スケジュールはあえなく破綻する。"

    "雪ノ下の性格や今の状況を鑑みれば、無理がたたって体調を崩すなんてことは、十分あり得る話だ。"

    show head yukino school_uniform face_right stare
    voice "audio/voice/02/YUK/03/YUK/yuk017.ogg"
    yukino "「本当に大丈夫だから」"

    hide head
    voice "audio/voice/02/YUK/03/HA/ha021.ogg"
    hachiman "「……いや、ダメだ。自分でもわかってんだろ。お前ひとりに作業を全振りするのは、リスクが高すぎる」"

    show yukino school_uniform mid_right annoyed
    with dissolve
    show head yukino school_uniform face_right annoyed
    voice "audio/voice/02/YUK/03/YUK/yuk018.ogg"
    yukino "「……っ！」"

    hide head
    voice "audio/voice/02/YUK/03/HA/ha022.ogg"
    hachiman "「ここ数日の進捗状況を見たら、手が足りていないのは明らかだ。演奏会は由比ヶ浜もいるし、残りのタスク的にも多少俺が抜けたところで大きな影響はない」"

    voice "audio/voice/02/YUK/03/HA/ha023.ogg"
    hachiman "「ページを作ったりデザインしたりは力になれるかわからんが、それ以外でも手伝えることのひとつやふたつはあるだろ」"

    voice "audio/voice/02/YUK/03/HA/ha024.ogg"
    hachiman "「何より、お前が余計なことを考えずに作業に集中できる」"

    show head yukino school_uniform face_right annoyed
    voice "audio/voice/02/YUK/03/YUK/yuk019.ogg"
    yukino "「それは……そうかもしれないけれど……」"

    hide head
    "雪ノ下は声を詰まらせ、浅く唇を噛む。"

    "それきり言葉は出てこない。"

    show bg clubroom evening at kan_cam(1.5, 320, 113.3), Transform(matrixcolor=TintMatrix("#5e5e5e"))
    with Dissolve(0.5)
    "雪ノ下はそもそも、ひとりで何かを成し遂げようとするきらいがある。だが今回は、特にその傾向が強い。"

    "何が雪ノ下をそうさせているのか、俺には皆目見当がつかない。"

    "そして、それを言わないということは、尋ねたところで答えようとしないだろう。だから詮索する意味はない。"

    "だが、少なくとも……今の状況はまちがっている。"

    "このまま、全てが終わるまで沈黙を続けてしまえば、きっと取り返しのつかないことになる。"

    "バレンタインフェスについての話だけじゃない。"

    "奉仕部の存続云々についての話だけじゃない。"

    "俺と彼女の在り方まで含めた話だ。"

    "俺も雪ノ下も人付き合いが死ぬほど下手だから、自身を納得させる枷がなければ、まともに関係性を維持できないのだろう。"

    "けれど、その枷は遠からず外れてしまう。今回の廃部騒動でまざまざ思い知らされ、いつか来る終わりに思い至ってしまった。"

    "だから俺は、今、言わなければならない。"

    "この瞬間を、この場所を、この関係を。"

    "手放したくはないのだから。"

    show bg clubroom evening at kan_cam(1.5, 320, 113.3), Transform(matrixcolor=TintMatrix("#fff"))
    with Dissolve(0.5)
    voice "audio/voice/02/YUK/03/HA/ha025.ogg"
    hachiman "「雪ノ下」"

    play music "audio/bgm/bgm18_thinking_it_over_loop.ogg"
    show head yukino school_uniform face_right annoyed
    voice "audio/voice/02/YUK/03/YUK/yuk020.ogg"
    yukino "「……なに？」"

    hide head
    voice "audio/voice/02/YUK/03/HA/ha026.ogg"
    hachiman "「俺はお前を助けたい、……と、思ってる」"

    show head yukino school_uniform face_right annoyed
    voice "audio/voice/02/YUK/03/YUK/yuk021.ogg"
    yukino "「……もう十分すぎるほど助けてもらったわ」"

    hide head
    "こんな言葉で伝わるかはわからない。"

    voice "audio/voice/02/YUK/03/HA/ha027.ogg"
    hachiman "「そうじゃない。そういうことじゃない」"

    "こんな言葉、伝わらなくても構わない。"

    voice "audio/voice/02/YUK/03/HA/ha028.ogg"
    hachiman "「いつか、助ける……って。ずっとそのつもりでいたんだ」"

    show yukino school_uniform mid_right surprised
    with dissolve
    show head yukino school_uniform face_right surprised
    voice "audio/voice/02/YUK/03/YUK/yuk022.ogg"
    yukino "「……っ！」"

    hide head
    "ただ、この言葉がずっと胸の内に残り続けていた。"

    scene white
    with Dissolve(0.5)
    show layer master at Transform(matrixcolor=BrightnessMatrix(0.45))
    pause 0.6
    scene white
    show yukino coat near_left annoyed at kan_ch01_stand(960) zorder 3
    with Dissolve(0.5)
    "あの日、クリスマスカラーで彩られた世界で。"

    "青白く照らし出された白亜の城を背に、真っ白いコートを羽織り、泣き出しそうな顔で微笑む彼女。"

    "高貴で儚いその姿に、息が詰まった。"

    "どこまでも落ちてゆくような浮遊感が訪れるその刹那。"

    show yukino coat near_left vhappy
    with dissolve
    "彼女はひそやかに囁いて、俺はそれに答えずにいた。"

    "けれど、確かに。約束とも呼べない約束を、彼女とした。"

    scene white
    with Dissolve(0.5)
    show layer master
    pause 0.7
    scene bg clubroom evening at kan_cam(1.5, 320, 113.3)
    show yukino school_uniform mid_right surprised at kan_ch01_stand(960) zorder 3
    with Dissolve(0.5)
    voice "audio/voice/02/YUK/03/HA/ha029.ogg"
    hachiman "「けど、俺は……いつかとか、その時が来たらとか、そういうのじゃなくて……」"

    voice "audio/voice/02/YUK/03/HA/ha030.ogg"
    hachiman "「いつだって当たり前に……お前を助けたい。ずっとそんな関係でいられるなら、それがいいと思ってる」"

    show yukino school_uniform mid_right blush
    with dissolve
    show head yukino school_uniform face_right blush
    voice "audio/voice/02/YUK/03/YUK/yuk023.ogg"
    yukino "「ずっと、って……」"

    hide head
    voice "audio/voice/02/YUK/03/HA/ha031.ogg"
    hachiman "「さすがに永久ってわけにはいかないが……まぁ、可能な限り、だな」"

    show yukino school_uniform mid_center avoid
    with dissolve
    show head yukino school_uniform face_center avoid
    voice "audio/voice/02/YUK/03/YUK/yuk024.ogg"
    yukino "「…………っ」"

    hide head
    "喉はカラカラに枯れて、全身が汗で濡れる。"

    "できることなら、こんな話はしたくなかった。あの約束だって、俺が後生大事に抱え込んで、しまい込んでいたかった。"

    "けど、今しかない。踏み込むならここしかない。"

    "彼女とふたりきりで過ごしたあの時間、土産屋でのたわいもないやり取り、一生続けたって飽きる気がしない言い合い、ほんのかすか袖口に感じた温もり。"

    "あの瞬間を知ってしまった今となっては、それをいつか失う事実に耐えられる気がしない。"

    show head yukino school_uniform face_center avoid
    voice "audio/voice/02/YUK/03/YUK/yuk025.ogg"
    yukino "「…………」"

    show yukino school_uniform mid_right blush
    with dissolve
    show head yukino school_uniform face_right blush
    voice "audio/voice/02/YUK/03/YUK/yuk026.ogg"
    yukino "「私……。私ね……」"

    voice "audio/voice/02/YUK/03/YUK/yuk027.ogg"
    yukino "「この部活、結構気に入ってた。馬鹿みたいな言い合いも楽しかった。一緒に仕事してうまくできた時は嬉しくなった」"

    voice "audio/voice/02/YUK/03/YUK/yuk028.ogg"
    yukino "「喧嘩して気まずくなるのだって初めてで苦しかった。誰かと出かけるのも慣れてなくて、恥ずかしくて、少しドキドキした……」"

    voice "audio/voice/02/YUK/03/YUK/yuk029.ogg"
    yukino "「……たぶん、好きだった」"

    voice "audio/voice/02/YUK/03/YUK/yuk030.ogg"
    yukino "「そんな大切なものが、自分にできるだなんて思ってなかった。……あなたのおかげ。ありがとう」"

    hide head
    voice "audio/voice/02/YUK/03/HA/ha032.ogg"
    hachiman "「……礼を言われるようなことはしてない。お互い様だろ。俺も似たようなもんだ」"

    show head yukino school_uniform face_right blush
    voice "audio/voice/02/YUK/03/YUK/yuk031.ogg"
    yukino "「そう……、でもやっぱりお礼を言うのは私のほうだと思うわ。今までも、大変なことはたくさんあって、そのたびにあなたに助けてもらってた。気づけば、いつも貴方を頼っていた……」"

    hide head
    voice "audio/voice/02/YUK/03/HA/ha033.ogg"
    hachiman "「そんなことねぇだろ……。別に俺が何かしたわけじゃない」"

    show head yukino school_uniform face_right blush
    voice "audio/voice/02/YUK/03/YUK/yuk032.ogg"
    yukino "「いいえ……。奉仕部がなくなるかもって言われたとき、本当はすごく怖かったの……。でも、あなたがいるから大丈夫かもって……」"

    hide head
    voice "audio/voice/02/YUK/03/HA/ha034.ogg"
    hachiman "「信頼が重いな。びっくりするわ」"

    show head yukino school_uniform face_right blush
    voice "audio/voice/02/YUK/03/YUK/yuk033.ogg"
    yukino "「私も驚いた。自然にそう思ってたんだもの」"

    show yukino school_uniform mid_right annoyed
    with dissolve
    show head yukino school_uniform face_right annoyed
    voice "audio/voice/02/YUK/03/YUK/yuk034.ogg"
    yukino "「でも、それで気づいたの。このままだとずっとあなたに頼り続けてしまう。だからそれを変えたくなった……。ちゃんとしないといけないんだって……」"

    show yukino school_uniform mid_left annoyed
    with dissolve
    show head yukino school_uniform face_left annoyed
    voice "audio/voice/02/YUK/03/YUK/yuk035.ogg"
    yukino "「なのに、助けたいなんて言われたら、ほんとにダメになっちゃう……。そんなのまるで共依存みたいじゃない」"

    hide head
    voice "audio/voice/02/YUK/03/HA/ha035.ogg"
    hachiman "「…………っ」"

    show head yukino school_uniform face_left annoyed
    voice "audio/voice/02/YUK/03/YUK/yuk036.ogg"
    yukino "「こんな関係、きっといつか破綻するわ」"

    voice "audio/voice/02/YUK/03/YUK/yuk037.ogg"
    yukino "「ひとりでもできるって、ひとりで大丈夫だって証明できて、そうして初めてあなたの……」"

    show yukino school_uniform mid_right stare
    with dissolve
    show head yukino school_uniform face_right stare
    voice "audio/voice/02/YUK/03/YUK/yuk038.ogg"
    yukino "「あなたたちの隣にいられると思う」"

    voice "audio/voice/02/YUK/03/YUK/yuk039.ogg"
    yukino "「だから、今は少し距離を置かせてほしい。この関係を……奉仕部を続けるために、必要なことだと思うの。これからもあなたたちと一緒にいるために」"

    hide head
    voice "audio/voice/02/YUK/03/HA/ha036.ogg"
    hachiman "「ずっと続けるために、か……」"

    show yukino school_uniform mid_right frown
    with dissolve
    show head yukino school_uniform face_right frown
    voice "audio/voice/02/YUK/03/YUK/yuk040.ogg"
    yukino "「……ダメ、かしら？」"

    hide head
    voice "audio/voice/02/YUK/03/HA/ha037.ogg"
    hachiman "「…………いや」"

    "予想だにしていなかった返答に、面食らいはしたものの、どこかで安堵している俺がいた。"

    voice "audio/voice/02/YUK/03/HA/ha038.ogg"
    hachiman "「……そう、だな……」"

    voice "audio/voice/02/YUK/03/HA/ha039.ogg"
    hachiman "「……わかった。余計な手出しはしない。……お前に任せる」"

    show yukino school_uniform mid_right vhappy
    with dissolve
    show head yukino school_uniform face_right vhappy
    voice "audio/voice/02/YUK/03/YUK/yuk041.ogg"
    yukino "「えぇ、ありがとう……」"

    hide head
    voice "audio/voice/02/YUK/03/HA/ha040.ogg"
    hachiman "「ただ、作業自体に遅れが出てるのは事実だ。だから、ひとつ条件つけていいか」"

    show yukino school_uniform mid_right pout
    with dissolve
    show head yukino school_uniform face_right pout
    voice "audio/voice/02/YUK/03/YUK/yuk042.ogg"
    yukino "「条件によるけれど……」"

    hide head
    voice "audio/voice/02/YUK/03/HA/ha041.ogg"
    hachiman "「たいした条件じゃない。一色にも作業してもらってくれ。というか手伝わせろ。それだけ約束してくれればいい」"

    show yukino school_uniform mid_right frown
    with dissolve
    show head yukino school_uniform face_right frown
    voice "audio/voice/02/YUK/03/YUK/yuk043.ogg"
    yukino "「けれど……」"

    hide head
    voice "audio/voice/02/YUK/03/HA/ha042.ogg"
    hachiman "「生徒会も噛んでる以上、あいつだって責任者のひとりだ。小冊子を間に合わせる責任と義務がある。共同で作業に当たるのは当然のことだ。……違うか？」"

    show yukino school_uniform mid_right pout
    with dissolve
    show head yukino school_uniform face_right pout
    voice "audio/voice/02/YUK/03/YUK/yuk044.ogg"
    yukino "「……そうね。そうさせてもらうわ」"

    play sound "audio/sfx/interactions/se01_00_message_ping.ogg"
    show yukino school_uniform mid_left pout
    with dissolve
    show head yukino school_uniform face_left pout
    voice "audio/voice/02/YUK/03/YUK/yuk045.ogg"
    yukino "「じゃあ私は生徒会室に行ってくるわ」"

    hide head
    voice "audio/voice/02/YUK/03/HA/ha043.ogg"
    hachiman "「……おぅ」"

    play sound "audio/sfx/doors/se04_307_club_door_open.ogg"
    stop music fadeout 0.4
    hide yukino
    with dissolve
    voice "audio/voice/02/YUK/03/HA/ha044.ogg"
    hachiman "「はぁ……」"

    "緊張の糸が切れたからか、深いため息が漏れる。"

    play music "audio/bgm/bgm68_and_so_they_decide_loop.ogg"
    "——ずっと一緒にいるために、ひとりでも大丈夫だと証明したい。"

    "その言葉は、確かに雪ノ下雪乃らしい言説ではある。"

    "互いに自立すればこそ、頼るでも寄りかかるでもなく、支え合うことができる。"

    "一方的に助けるような状態なんていずれ限界が来るだろう。"

    "ひとりで生きられるから、ひとりでできるから、きっと誰かと生きていける。"

    "そのスタンスは、俺も彼女も変わらないはずであり、これまでもこの先も共有していくものだ。"

    "だから、何も問題はない。俺たちはこの先もこの関係性を保っていける。"

    "互いに想いをぶつけ合った上で、なお関係を保てるのならば……それ以上の何を望むというのか。"

    "だから、何も問題はない。"

    "支え合う、助け合う、寄り添い合う、頼り合う……。必ずしもそれらだけを指して、絆と呼ぶものではないはずなのだから。"

    "彼女がそう望むのであれば——"

    "言い聞かせるように、口の中だけで呟いて、俺は漏れ出そうな声を飲み込んだ。"

    stop music fadeout 1.0
    scene ending blank_a
    with Dissolve(0.5)
    pause 1.8
    scene black
    with Dissolve(0.8)
    pause 1.5
    return
