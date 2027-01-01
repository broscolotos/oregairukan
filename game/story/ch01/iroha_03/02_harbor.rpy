label ch01_iroha_03_harbor:
    scene black
    with Dissolve(0.5)
    pause 3.1
    scene bg shop_exterior day at kan_cam(1.5, 13.33, 180)
    show yukino coat mid_right pout at kan_ch01_stand(552) zorder 3
    show yui coat mid_center vhappy at kan_ch01_stand(1368) zorder 2
    with Dissolve(0.5)
    show head yui coat face_center vhappy
    voice "audio/voice/01/IRO/03/YUI/yui004.ogg"
    yui "We're here!"

    show head yukino coat face_right pout
    voice "audio/voice/01/IRO/03/YUK/yuk004.ogg"
    yukino "It was closer than I thought."

    hide head
    voice "audio/voice/01/IRO/03/HA/ha010.ogg"
    hachiman "......Ohh."

    scene bg shop_exterior day
    with dissolve
    "With red tiles laid out, and vegetation you'd see in the Bay Area, it really has this open, overseas harbor vibe. Not that I've been overseas."

    hachiman "(Eh? I have a fancy spot like this close to my house? This is Chiba? Hello?)"

    show iroha coat mid_center vhappy at kan_ch01_stand(960) zorder 3
    with dissolve
    show head iroha coat face_center vhappy
    voice "audio/voice/01/IRO/03/IR/ir006.ogg"
    iroha "What do you think? Looks pretty good, right?"

    show head yui coat face_right vhappy
    voice "audio/voice/01/IRO/03/YUI/yui005.ogg"
    yui "Yeah, it looks so good! Nice, Iroha-chan!"

    show iroha coat mid_left vhappy
    with dissolve
    show head iroha coat face_left vhappy
    $ kan_face_at(1.8, "iroha happy")
    voice "audio/voice/01/IRO/03/IR/ir007.ogg"
    iroha "Thank you! What do you think, senpai?"

    hide head
    voice "audio/voice/01/IRO/03/HA/ha011.ogg"
    hachiman "It's alright I guess. I can imagine couples flirting about here and chocolates being given and received pretty easily. I'd say it's an ideal location for Valentine's."

    show iroha coat mid_left sad
    with dissolve
    show head iroha coat face_left sad
    voice "audio/voice/01/IRO/03/IR/ir008.ogg"
    iroha "When you lay it out that bluntly, it doesn't really feel like praise..."

    hide iroha
    show yukino coat mid_center stare at kan_ch01_stand(552) zorder 3
    show yui coat mid_center happy at kan_ch01_stand(1368) zorder 2
    with dissolve
    show head yukino coat face_center stare
    voice "audio/voice/01/IRO/03/YUK/yuk005.ogg"
    yukino "It can't be helped, Isshiki-san. Here is far removed from Hikigaya-kun's usual locale. Now, and in the future."

    hide head
    voice "audio/voice/01/IRO/03/HA/ha012.ogg"
    hachiman "I really don't want to hear that from you..."

    show yui coat mid_left happy
    with dissolve
    show head yui coat face_left happy
    voice "audio/voice/01/IRO/03/YUI/yui006.ogg"
    yui "Hey, let's go check out the stores!"

    show yukino coat mid_center pout
    with dissolve
    show head yukino coat face_center pout
    voice "audio/voice/01/IRO/03/YUK/yuk006.ogg"
    yukino "Wait, Yuigahama-san. Let's capture images of the view outside. The sun won't be doing us any favors from this angle in the afternoon."

    hide yukino
    hide yui
    show iroha coat mid_center happy at kan_ch01_stand(960) zorder 3
    with dissolve
    show head iroha coat face_center happy
    voice "audio/voice/01/IRO/03/IR/ir009.ogg"
    iroha "Oh, I see. As expected of Yukinoshita-senpai. Please wait a moment."

    play sound "audio/sfx/interactions/se01_10_paper_bag_rustle.ogg"
    hide iroha
    with dissolve
    voice "audio/voice/01/IRO/03/IR/ir010.ogg"
    show iroha speaking
    iroha "It should be... Ah, here it is. There."
    show iroha -speaking

    stop sound
    show iroha coat mid_center happy at kan_ch01_stand(960) zorder 3
    with dissolve
    hide head
    voice "audio/voice/01/IRO/03/HA/ha013.ogg"
    hachiman "Is that your camera, Isshiki?"

    show head iroha coat face_center happy
    voice "audio/voice/01/IRO/03/IR/ir011.ogg"
    show iroha speaking
    iroha "It's the Student Council's. My phone would work too, but since we have it, let's use it."
    show iroha -speaking

    play sound "audio/sfx/tech/se03_303_camera_focus_beep.ogg"
    hide head
    hachiman "(She's looking through the viewfinder all serious... Isshiki's really excited about being here.)"

    show iroha coat mid_left happy
    with dissolve
    show head iroha coat face_left happy
    voice "audio/voice/01/IRO/03/IR/ir012.ogg"
    iroha "And it's ready. And since you're all already here, could you please pose in the photos?"

    scene bg shop_exterior day at kan_cam(1.5, 13.33, 180)
    show yukino coat mid_center unimpressed at kan_ch01_stand(552) zorder 3
    show yui coat mid_left vhappy at kan_ch01_stand(1368) zorder 2
    with dissolve
    show head yui coat face_left vhappy
    voice "audio/voice/01/IRO/03/YUI/yui007.ogg"
    yui "Yeah! We will!"

    hide head
    voice "audio/voice/01/IRO/03/HA/ha014.ogg"
    hachiman "What? You don't need us there."

    show yui coat mid_left frown
    with dissolve
    show head yui coat face_left frown
    voice "audio/voice/01/IRO/03/YUI/yui008.ogg"
    yui "Eh? Come on, let's take them together!"

    show yukino coat mid_center pout
    with dissolve
    show head yukino coat face_center pout
    voice "audio/voice/01/IRO/03/YUK/yuk007.ogg"
    yukino "We didn't come to play around, Yuigahama-san. Wouldn't it be enough if we just take pictures of the setting?"

    show head yui coat face_left frown
    voice "audio/voice/01/IRO/03/YUI/yui009.ogg"
    yui "Eh? Come on, it's fine, isn't it? Since we're all here. Yukinon, please!"

    show yukino coat mid_center concerned
    with dissolve
    show head yukino coat face_center concerned
    voice "audio/voice/01/IRO/03/YUK/yuk008.ogg"
    yukino "...Can't be helped. Only this time."

    hide head
    hachiman "(She folded so quick! Aren't you too indulgent to her, Yukinoshita-san?)"

    show yui coat mid_center vhappy
    with dissolve
    show head yui coat face_center vhappy
    voice "audio/voice/01/IRO/03/YUI/yui010.ogg"
    yui "Yay! Come on, Hikki, get over here!"

    hide head
    voice "audio/voice/01/IRO/03/HA/ha015.ogg"
    hachiman "Alright, fine..."

    scene bg shop_exterior day
    show iroha coat mid_center happy at kan_ch01_stand(960) zorder 3
    with dissolve
    show head iroha coat face_center happy
    voice "audio/voice/01/IRO/03/IR/ir013.ogg"
    iroha "Now please stand in the middle, senpai."

    hide head
    voice "audio/voice/01/IRO/03/HA/ha016.ogg"
    hachiman "Eh? Can't I just stand at the end?"

    show head iroha coat face_center happy
    voice "audio/voice/01/IRO/03/IR/ir014.ogg"
    iroha "If you do, you'd just look incredibly suspicious, wouldn't you? It can be presented as direct evidence when you do something to them, you know?"

    hide head
    voice "audio/voice/01/IRO/03/HA/ha017.ogg"
    hachiman "I'm not intending on doing anything to them..."

    show iroha coat mid_left happy
    with dissolve
    show head iroha coat face_left happy
    voice "audio/voice/01/IRO/03/IR/ir015.ogg"
    iroha "And there's a nice balance when you're in the middle, senpai. Ah, Yukinoshita-senpai, Yuigahama-senpai, could you stand closer to senpai?"

    scene bg shop_exterior day at kan_cam(1.5, 13.33, 180)
    show yukino coat mid_right frown at kan_ch01_stand(582) zorder 3
    show yui coat mid_center happy at kan_ch01_stand(1338) zorder 2
    with dissolve
    show head yukino coat face_right frown
    voice "audio/voice/01/IRO/03/YUK/yuk009.ogg"
    yukino "I-Is this fine?"

    show head iroha coat face_center happy
    voice "audio/voice/01/IRO/03/IR/ir016.ogg"
    iroha "That's way better! Ah, it's a group photo, so please show a more fun vibe and don't just stand still."

    show yui coat mid_left vhappy
    with dissolve
    show head yui coat face_left vhappy
    voice "audio/voice/01/IRO/03/YUI/yui011.ogg"
    yui "Yeah, okay! Yay~!"

    show head iroha coat face_center vhappy
    voice "audio/voice/01/IRO/03/IR/ir017.ogg"
    iroha "Ah, exactly. That looks nice, Yui-senpai!"

    show yui coat mid_left happy
    with dissolve
    show head yui coat face_left happy
    voice "audio/voice/01/IRO/03/YUI/yui012.ogg"
    yui "Come on, you too, Yukinon!"

    show yukino coat mid_center frown
    with dissolve
    show head yukino coat face_center frown
    voice "audio/voice/01/IRO/03/YUK/yuk010.ogg"
    yukino "L-Like this?"

    scene bg shop_exterior day
    show iroha coat mid_left happy at kan_ch01_stand(960) zorder 3
    with dissolve
    show head iroha coat face_left happy
    voice "audio/voice/01/IRO/03/IR/ir018.ogg"
    iroha "Uh... You're a bit stiff, but I think that can be appealing in it's own way. And senpai..."

    show iroha coat mid_center annoyed
    with dissolve
    show head iroha coat face_center annoyed
    voice "audio/voice/01/IRO/03/IR/ir019.ogg"
    iroha "Why are you holding up two piece signs with that sour face? Take this seriously, please."

    hide head
    voice "audio/voice/01/IRO/03/HA/ha018.ogg"
    hachiman "Eh? You said to look like we're having fun, so I tried looking like a normie..."

    show head iroha coat face_center annoyed
    voice "audio/voice/01/IRO/03/IR/ir020.ogg"
    iroha "Oh. I thought you were mimicking a crayfish. One that's on the verge of death and that stinks too."

    hide head
    voice "audio/voice/01/IRO/03/HA/ha019.ogg"
    hachiman "Was there a point to adding those at the end?"

    show iroha coat mid_center happy
    with dissolve
    show head iroha coat face_center happy
    voice "audio/voice/01/IRO/03/IR/ir021.ogg"
    iroha "Jeez, you can just stand normally, senpai. Can I have you two move a bit closer to the center, please?"

    scene bg shop_exterior day at kan_cam(1.5, 13.33, 180)
    show yukino coat mid_center frown at kan_ch01_stand(612) zorder 3
    show yui coat mid_left pout at kan_ch01_stand(1308) zorder 2
    with dissolve
    hide head
    hachiman "(Aren't we a little too close now? Won't getting a bit of distance now actually be beneficial? Damn, Yuigahama's eyelashes are long...)"

    show yui coat mid_left blush
    with dissolve
    show head yui coat face_left blush
    voice "audio/voice/01/IRO/03/YUI/yui013.ogg"
    yui "Hikki, you're looking over here too much."

    hide head
    voice "audio/voice/01/IRO/03/HA/ha020.ogg"
    hachiman "S-Sorry."

    show yukino coat mid_center pout
    with dissolve
    show head yukino coat face_center pout
    voice "audio/voice/01/IRO/03/YUK/yuk011.ogg"
    yukino "Isshiki-san, I encourage you to take that photo now."

    show yui coat mid_left happy
    with dissolve
    hide head
    voice "audio/voice/01/IRO/03/IR/ir022.ogg"
    iroha "Sure. Here I go, ready?"

    play sound "audio/sfx/tech/se03_303_camera_focus_beep.ogg"
    with Fade(0.05, 0.0, 0.15, color="#fff")
    pause 1.8
    scene bg shop_exterior day
    show iroha coat mid_center happy at kan_ch01_stand(960) zorder 3
    with dissolve
    show head iroha coat face_center happy
    voice "audio/voice/01/IRO/03/IR/ir023.ogg"
    iroha "Okay! Senpai, your face is crazy. You look like a crayfish."

    hide head
    voice "audio/voice/01/IRO/03/HA/ha021.ogg"
    hachiman "Even my face? That's not okay at all though?"

    show iroha coat mid_center vhappy
    with dissolve
    show head iroha coat face_center vhappy
    voice "audio/voice/01/IRO/03/IR/ir024.ogg"
    iroha "I think it's fine. It's like you after all."

    hide head
    hachiman "(What even is \"like me\"...)"

    show head yukino coat face_left pout
    voice "audio/voice/01/IRO/03/YUK/yuk012.ogg"
    yukino "That took more time than I thought. Let's hurry up and look around inside."

    scene black
    with Dissolve(0.5)
    pause 2.1
    scene bg family_restaurant day at kan_cam(1.5, 40, 60)
    show iroha coat mid_left happy at kan_ch01_stand(960) zorder 3
    with Dissolve(0.5)
    show head iroha coat face_left happy
    voice "audio/voice/01/IRO/03/IR/ir025.ogg"
    iroha "Now then senpai, decide where we're going, please."

    hide head
    voice "audio/voice/01/IRO/03/HA/ha022.ogg"
    hachiman "Eh? I'm deciding?"

    show iroha coat mid_center happy
    with dissolve
    show head iroha coat face_center happy
    voice "audio/voice/01/IRO/03/IR/ir026.ogg"
    iroha "I told you we should think of this as a real date to collect material, didn't I? So please do the escorting♪"

    hide head
    hachiman "(She's definitely just politely pushing the troublesome things onto me...)"

    scene bg family_restaurant day
    with dissolve
    hachiman "(Well, I'm working either way. Let's give it some real thought...)" (interact=False)

    return
