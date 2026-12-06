# Mental Cycle — Main Script
# Day 1: Morning

label start:
    scene bg bedroom_dim
    play music "audio/ambient_indoor.ogg" fadein 1.0
    
    "Mara stares at the ceiling. The light through the curtains feels too bright today."
    
    menu:
        "Open the curtains":
            $ anxiety += 10
            $ curtain_open = True
            jump day_one_outside_attempt
        "Leave them closed":
            $ anxiety -= 5
            $ curtain_open = False
            jump day_one_inside

label day_one_outside_attempt:
    scene bg bedroom_bright
    "The light floods in. Mara squints. Outside feels closer than usual."
    jump day_one_end

label day_one_inside:
    scene bg bedroom_dim
    "The room stays dim. Familiar. Safe."
    jump day_one_end

label day_one_end:
    jump day_two
