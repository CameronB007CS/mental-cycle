# Mental Cycle — Day 4

label day_four:
    scene bg bedroom_dim
    play music "audio/ambient_uneasy.ogg" fadein 1.0

    "Four days in. The walls feel closer."
    "Kay sent a message this morning. She wants to visit."

    menu:
        "Say yes":
            $ spoke_to_kay = True
            $ anxiety += 15
            jump day_four_kay_visit
        "Ask for another day":
            $ anxiety += 5
            jump day_four_delay
        "Don't reply":
            $ anxiety -= 5
            jump day_four_silence

label day_four_kay_visit:
    "Mara spends an hour tidying. She's not sure why."
    "When Kay knocks, Mara opens the door exactly two inches."
    "Kay doesn't mention it."
    jump day_four_end

label day_four_delay:
    "Mara types and deletes the message three times."
    "She sends: 'maybe tomorrow'"
    "Kay replies with a heart."
    jump day_four_end

label day_four_silence:
    "The notification sits there all day."
    "By evening Mara turns her phone face down."
    jump day_four_end

label day_four_end:
    jump day_five
