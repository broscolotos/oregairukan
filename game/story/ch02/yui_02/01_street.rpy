define ch02_yui_02_chat = (
    ("yui", 37, 122, 934, 187, "Hikki, is it going alright? (?´・ω・`) We're at the home education room n we're getting ready! d(・ω・o)"),
    ("hachiman", 318, 404, 970, 105, "I just finished buying the stuff. I'm omw back."),
    ("yui", 520, 603, 480, 106, "Gotcha! (*`・ω・)ゞ"),
)


label ch02_yui_02_street:
    window auto hide
    play music "audio/bgm/bgm09_their_everyday_never_changes_loop.ogg"
    scene bg city_street evening
    with Fade(0.5, 2.5, 0.5)
    "I went to buy whatever they needed, pedaling my bike and arriving at the local supermarket. I compared what I put in my store bag with the list that Yukinoshita had made."

    hachiman "(...Alright. This should be everything.)"

    play sound "audio/sfx/tech/se03_00l_phone_vibrate_loop.ogg"
    voice "audio/voice/02/YUI/02/HA/ha000.ogg"
    hachiman "Hm? It's from Yuigahama..."

    window hide
    call screen kan_chapter_chat(ch02_yui_02_chat, 1)

    call screen kan_chapter_chat(ch02_yui_02_chat, 2)

    call screen kan_chapter_chat(ch02_yui_02_chat, 3)
    window auto

    return
