# The order of the story. Chapter flows call their scenes in order.

label start:
    call ch00_common_01 from _call_ch00_common_01
    call ch01 from _call_ch01
    call ch02 from story_after_ch02
    call ch03 from _call_ch03

    $ kan_ending = kan_story_ending(kan_story_choices, kan_story_visits, persistent.kan_cleared_endings)
    if kan_ending is not None:
        $ kan_ending_label = "ending_bad_00" if kan_ending == KanRoute.BAD else "ending_" + kan_ending
        if renpy.has_label(kan_ending_label):
            call expression kan_ending_label from story_after_ending
            $ persistent.kan_cleared_endings |= {kan_ending}
            $ renpy.save_persistent()
            call screen kan_clear_notice(KAN_ENDING_TITLES[kan_ending]) with dissolve
    return
