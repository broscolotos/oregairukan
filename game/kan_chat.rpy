image kan_chat_yui = Crop((1930, 644, 148, 144), "gui/chips/data01.png")
image kan_chat_iroha = Crop((2080, 644, 148, 144), "gui/chips/data01.png")
image kan_chat_hachiman = Crop((2380, 644, 148, 144), "gui/chips/data01.png")

style kan_chat_text:
    font gui.text_font
    size 38
    color "#252522"

# `messages` holds one (sender, avatar y, bubble y, bubble width, bubble height, text) per bubble,
# measured from the original's phone chat. Hachiman's bubbles end at x 1376, everyone else's sit on the left.
screen kan_chapter_chat(messages, shown):
    modal True
    key "dismiss" action Return()

    if renpy.is_skipping():
        timer 0.01 action Return()

    add Solid("#0003")
    for sender, avatar_y, y, w, h, message in messages[:shown]:
        if sender != "hachiman":
            add "kan_chat_" + sender pos (380, avatar_y)
            frame:
                pos (540, y)
                xysize (w, h)
                if h < 140:
                    padding (70, 6, 28, 6)
                    background Frame(Crop((2560, 466, 200, 108), "gui/chips/data01.png"), 78, 40, 42, 40)
                else:
                    padding (70, 4, 35, 4)
                    background Frame(Crop((2140, 467, 200, 162), "gui/chips/data01.png"), 78, 44, 42, 44)
                text message style "kan_chat_text" substitute False yalign 0.5
        else:
            add "kan_chat_hachiman" pos (1396, avatar_y)
            frame:
                pos (1376 - w, y)
                xysize (w, h)
                if w < 200:
                    padding (14, 0, 36, 0)
                    background Crop((2350, 467, 200, 108), "gui/chips/data01.png")
                else:
                    padding (35, 4, 70, 4)
                    background Frame(Crop((2350, 467, 200, 108), "gui/chips/data01.png"), 42, 40, 70, 40)
                text message style "kan_chat_text" substitute False align (0.5, 0.5)
