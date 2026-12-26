label ch03_hiratsuka_02_window:
    stop sound
    window auto hide
    pause 0.6
    scene ev hiratsuka_window a
    with Dissolve(0.7)
    voice "audio/voice/03/SIZ/02/HA/ha008.ogg"
    hachiman "Hey, sensei."

    voice "audio/voice/03/SIZ/02/SIZ/siz009.ogg"
    hiratsuka "Hm? What's wrong?"

    voice "audio/voice/03/SIZ/02/HA/ha009.ogg"
    hachiman "If... and I mean if..."

    voice "audio/voice/03/SIZ/02/HA/ha010.ogg"
    hachiman "If I ever wanted to see you again, could I?"

    voice "audio/voice/03/SIZ/02/SIZ/siz010.ogg"
    hiratsuka "「…………」"

    voice "audio/voice/03/SIZ/02/SIZ/siz011.ogg"
    hiratsuka "Fu, I see."

    voice "audio/voice/03/SIZ/02/SIZ/siz012.ogg"
    hiratsuka "... Yeah. I'll wait for you. So come and see me, Hikigaya."

    voice "audio/voice/03/SIZ/02/IR/ir010.ogg"
    iroha "Um, what are you two doing~? Please come out already~! I can't lock the door like this~!"

    voice "audio/voice/03/SIZ/02/SIZ/siz013.ogg"
    hiratsuka "Right, sorry. We'll be right there. ...Let's go then."

    voice "audio/voice/03/SIZ/02/HA/ha011.ogg"
    hachiman "Alright."

    play sound "audio/sfx/steps/se00_02_walking_away_1.ogg"
    scene black
    with Dissolve(1.2)
    pause 5.0
    scene bg sky day
    with Dissolve(1.1)
    "It's a promise. A promise of reunion between just me and Hiratsuka-sensei."

    "Parting and reuniting."

    "As we learn to let buds blossom and to not only say \"goodbye\", but also \"we'll meet again\", we will grow into adults."

    window auto hide
    stop music fadeout 2.0
    scene black
    with Dissolve(1.0)
    pause 2.0
    return
