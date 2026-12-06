# Mental Cycle — Day 5
# Main branching point leading to endings

label day_five:
    scene bg bedroom_morning
    play music "audio/ambient_indoor.ogg" fadein 1.0

    "Day five. Something feels different today."
    "The curtains are letting in more light than usual."

    menu:
        "Get up and make breakfast":
            $ anxiety -= 10
            jump day_five_routine
        "Stay in bed":
            $ anxiety += 10
            jump day_five_bed
        "Check your phone":
            jump day_five_phone

label day_five_routine:
    "Mara moves through the kitchen slowly."
    "It's small. Manageable. Hers."
    jump day_five_ending_check

label day_five_bed:
    "The ceiling again. Same water stain. Same corner of light."
    "Mara closes her eyes."
    jump day_five_ending_check

label day_five_phone:
    "Three messages from Danny. Two from Kay. One from a number she doesn't recognise."
    "She reads Danny's first."
    $ spoke_to_danny = True
    $ anxiety -= 5
    jump day_five_ending_check

label day_five_ending_check:
    if anxiety >= 70:
        jump ending_spiral
    elif anxiety >= 40:
        jump ending_stagnation
    else:
        jump ending_first_step
