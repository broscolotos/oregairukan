# Any of the three leads to Iroha's ending. Only the classroom is translated, so the labels of the
# other two do not exist yet and their cards stay disabled.
define KAN_IROHA_04_CARDS = {
    KanChoice.TENNIS_COURT: ("Tennis court", "ch02_iroha_04_tennis_court"),
    KanChoice.CLASSROOM: ("Classroom", "ch02_iroha_04_classroom"),
    KanChoice.HALLWAY: ("Hallway", "ch02_iroha_04_hallway"),
}

label ch02_iroha_04:
    call ch02_iroha_04_student_council_room from _call_ch02_iroha_04_student_council_room
    call expression KAN_IROHA_04_CARDS[kan_story_choices[KanPrompt.FINALE]][1] from ch02_iroha_04_after_choice
    call ch02_iroha_04_school_entrance from _call_ch02_iroha_04_school_entrance
    call ch02_iroha_04_harbor from _call_ch02_iroha_04_harbor
    return
