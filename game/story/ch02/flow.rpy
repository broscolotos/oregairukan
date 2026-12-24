label ch02:
    call ch02_common_01
    if kan_story_route(kan_story_choices, persistent.kan_cleared_endings) == KanRoute.YUI:
        call ch02_yui_01
    return
