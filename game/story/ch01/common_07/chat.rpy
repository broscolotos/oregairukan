image ch01_chat_yui = Crop((1930, 644, 148, 144), "gui/chips/data01.png")
image ch01_chat_hachiman = Crop((2380, 644, 148, 144), "gui/chips/data01.png")

style ch01_chat_text:
    font gui.text_font
    size 38
    color "#252522"

screen kan_chapter_chat(messages, shown):
    modal True
    key "dismiss" action Return()

    if renpy.is_skipping():
        timer 0.01 action Return()

    add Solid("#0003")
    add "ch01_chat_yui" pos (380, 34)
    frame:
        pos (540, 119)
        xysize (934, 148)
        padding (70, 4, 35, 4)
        background Frame(Crop((2140, 467, 200, 162), "gui/chips/data01.png"), 78, 44, 42, 44)
        text messages[0] style "ch01_chat_text" substitute False yalign 0.5

    if shown >= 2:
        add "ch01_chat_hachiman" pos (1396, 273)
        frame:
            pos (1194, 357)
            xysize (182, 112)
            padding (14, 0, 36, 0)
            background Crop((2350, 467, 200, 108), "gui/chips/data01.png")
            text messages[1] style "ch01_chat_text" substitute False align (0.5, 0.5)

    if shown == 3:
        add "ch01_chat_yui" pos (380, 475)
        frame:
            pos (540, 560)
            xysize (526, 110)
            padding (70, 6, 28, 6)
            background Frame(Crop((2560, 466, 200, 108), "gui/chips/data01.png"), 78, 40, 42, 40)
            text messages[2] style "ch01_chat_text" substitute False yalign 0.5
