# Mental Cycle — Ending Logic

label day_five_ending_check:
    if anxiety >= 70:
        jump ending_spiral
    elif anxiety >= 40:
        jump ending_stagnation
    else:
        jump ending_first_step

label ending_spiral:
    scene bg bedroom_dark
    "The curtains haven't moved in days. Mara doesn't remember when she last ate."
    "The world outside feels like a distant memory."
    return

label ending_stagnation:
    scene bg bedroom_dim
    "Some days are better than others. Mara hasn't made it outside yet."
    "But she answered the phone today. That's something."
    return

label ending_first_step:
    scene bg front_door
    "Mara's hand rests on the door handle. Her heart is racing."
    "But she turns it anyway."
    return
