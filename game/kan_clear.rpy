# The note shown after an ending, on the paper of the original's system messages.
screen kan_clear_notice(title):
    modal True
    key "dismiss" action Return()

    add Crop((1248, 1100, 1146, 653), "gui/chips/data01.png") pos (386, 214)
    vbox:
        align (0.5, 0.5)
        xmaximum 1060
        spacing 6
        text title font gui.text_font size 44 color "#4b7bee" xalign 0.5 text_align 0.5
        text "Clear" font gui.text_font size 44 color "#000" xalign 0.5
