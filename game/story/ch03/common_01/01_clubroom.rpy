label ch03_common_01_clubroom:
    window auto hide
    play music "audio/bgm/bgm29_service_club_awaits_requests_loop.ogg"
    scene bg clubroom evening
    with dissolve
    "The \"Valentine's with Chiba\" event went off without a hitch and peace returned to the service club."

    "A rich smell of tea in the air, the dry sound of pages turning and the girls' talking reigned in the clubroom."

    show iroha school_uniform mid_right happy at kan_ch01_stand(426) zorder 3
    show yukino school_uniform mid_center pout at kan_ch01_stand(960) zorder 2
    show yui school_uniform mid_left happy at kan_ch01_stand(1494) zorder 1
    with dissolve
    show head yukino school_uniform face_center pout
    voice "audio/voice/03/CMM/01/YUK/yuk000.ogg"
    yukino "Yuigahama-san. About the closing party, are we going to make it in time?"

    show yui school_uniform mid_left surprised
    with dissolve
    show head yui school_uniform face_left surprised
    voice "audio/voice/03/CMM/01/YUI/yui000.ogg"
    yui "Eh? Um... Oh, I think we should get going right about now."

    hide head
    voice "audio/voice/03/CMM/01/HA/ha000.ogg"
    hachiman "Let's get around to it then."

    show iroha school_uniform mid_right vhappy
    with dissolve
    show head iroha school_uniform face_right vhappy
    voice "audio/voice/03/CMM/01/IR/ir000.ogg"
    iroha "Okay!"

    play sound "audio/sfx/doors/se04_306_club_door_close_long.ogg"
    scene black
    with dissolve
    pause 1.3
    scene bg school_hallway evening
    with dissolve
    play sound "audio/sfx/doors/se04_311_club_room_lock.ogg"
    pause 1.5
    scene bg school_hallway evening
    show iroha school_uniform mid_center happy at kan_ch01_stand(426) zorder 3
    show yukino school_uniform mid_right pout at kan_ch01_stand(960) zorder 2
    show yui school_uniform mid_center happy at kan_ch01_stand(1494) zorder 1
    with dissolve
    hide head
    voice "audio/voice/03/CMM/01/HA/ha001.ogg"
    hachiman "Say, where are we supposed to go?"

    stop sound
    show yui school_uniform mid_center vhappy
    with dissolve
    show head yui school_uniform face_center vhappy
    voice "audio/voice/03/CMM/01/YUI/yui001.ogg"
    yui "A karaoke place at the station. It's pretty empty after 5 PM, so it's all-you-can-sing!"

    show iroha school_uniform mid_right happy
    with dissolve
    show head iroha school_uniform face_right happy
    voice "audio/voice/03/CMM/01/IR/ir001.ogg"
    iroha "Sounds good. They won't get mad at us if we're being loud and we get free refills."

    show yukino school_uniform mid_right stare
    with dissolve
    show head yukino school_uniform face_right stare
    voice "audio/voice/03/CMM/01/YUK/yuk001.ogg"
    yukino "Let's just make sure we don't go overboard and bother the staff, okay?"

    return
