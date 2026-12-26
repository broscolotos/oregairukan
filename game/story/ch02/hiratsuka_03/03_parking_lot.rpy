label ch02_hiratsuka_03_parking_lot:
    hide head
    window auto hide Dissolve(0.5)
    scene black
    with Dissolve(0.5)
    pause 2.2
    scene bg shop_exterior night
    show hiratsuka coat mid_left happy at kan_ch01_stand(960) zorder 3
    with Dissolve(0.5)
    show head hiratsuka coat face_left happy
    voice "audio/voice/02/SIZ/03/SIZ/siz049.ogg"
    hiratsuka "Now... it's about time we head back. We'll catch a cold if we stay here."

    hide head
    voice "audio/voice/02/SIZ/03/HA/ha042.ogg"
    hachiman "Thanks to the detour, my head's cooled off. Just a bit."

    play sound "audio/sfx/vehicle/se06_10_car_door_open.ogg"
    show hiratsuka coat mid_center happy
    with dissolve
    show head hiratsuka coat face_center happy
    voice "audio/voice/02/SIZ/03/SIZ/siz050.ogg"
    hiratsuka "Then that's all I could ask. Now, I'll properly escort you home, so get in the car."

    hide head
    voice "audio/voice/02/SIZ/03/HA/ha043.ogg"
    hachiman "...Okay."

    hide head
    window auto hide Dissolve(0.5)
    pause 0.5
    play ambient "audio/sfx/vehicle/se06_11_car_door_shut.ogg" noloop
    scene black
    with Dissolve(0.5)
    play sound "audio/sfx/vehicle/se06_01_car_drive_away.ogg"
    pause 0.6
    scene black
    with None
    hachiman "(The right answer, huh...)"

    window auto hide Dissolve(0.5)
    stop music fadeout 1.5
    pause 2.5
    return
