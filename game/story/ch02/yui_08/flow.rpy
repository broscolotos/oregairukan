# Only the cafe leads to Yui's ending. The other two stops have no translation yet, so their
# labels do not exist and their cards stay disabled.
define KAN_YUI_08_CARDS = {
    KanChoice.CAFE: ("Cafe", "ch02_yui_08_cafe"),
    KanChoice.WINDOW_SHOPPING: ("Window shopping", "ch02_yui_08_window_shopping"),
    KanChoice.SOUVENIR_SHOP: ("Souvenir shop", "ch02_yui_08_souvenir_shop"),
}

label ch02_yui_08:
    call ch02_yui_08_arcade from _call_ch02_yui_08_arcade
    call expression KAN_YUI_08_CARDS[kan_story_choices[KanPrompt.FINALE]][1] from ch02_yui_08_after_stop
    call ch02_yui_08_plaza from _call_ch02_yui_08_plaza
    return
