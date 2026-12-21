label ch01_common_06_school_ground:
    window auto hide
    play music "audio/bgm/bgm09_their_everyday_never_changes_loop.ogg"
    scene bg school_ground day at kan_cam(1.8, 26.67, 217.8)
    with dissolve
    "It's noon the next day. I'm at the special use building, next to the nurse's office and across from the cafeteria. The best place to be to eat your food."

    "I've been thinking about what we're going to do for the pamphlet and the Valentine's festival, but..."

    hachiman "(Nothing's coming to me. This is bad. Like, seriously bad.)"

    "Truth be told, ideas came to mind, but since I'm not exactly confident they'll work, I've been rejecting all of them in my head."

    hachiman "(Besides, thinking up something that's orientated towards lovers would be a tad difficult for me, don't you think? You can't just slap that on my daily quests.)"

    hachiman "(What about a level adjustment? I'm not finding any guides. Is this a bug? It makes me want to contact a non-existing customer support.)"

    hachiman "(I guess in the end the butt of the joke here is that I haven't actually reached the recommended level yet...)"

    "Anyhow, Yukinoshita, Yuigahama and Isshiki said they'll think of something, so faced with that, I have to try and come up with something adequate, too."

    play sound "audio/sfx/interactions/se01_10_paper_bag_rustle.ogg"
    scene bg school_ground day
    with dissolve
    hachiman "(I finished my lunch, so I think I'll wander around the school for a change of pace.)"

    hachiman "(Many CEOs and german philosophers have come up with ideas while on walks. When you're in trouble, following after the steps of great people is the best thing you can do.)"

    hachiman "(Now, where do I go...)" (interact=False)

    $ renpy.display_menu([
        ("Hallway||廊下", True),
        ("Entrance||昇降口", None),
        ("Roof||屋上", None),
    ], screen="kan_cards", _kwargs={"replay": True})

    return
