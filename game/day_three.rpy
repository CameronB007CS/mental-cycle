# Mental Cycle — Day 3
# The Door Sequence — core branching moment

label day_three:
    scene bg hallway
    play music "audio/ambient_tense.ogg" fadein 1.5

    "Mara stands in the hallway. She can hear the street outside."
    "The door is right there."

    menu:
        "Open it fully":
            $ anxiety += 20
            $ left_apartment = True
            jump day_three_outside
        "Open it on the chain":
            $ anxiety += 10
            jump day_three_chain
        "Step back":
            $ anxiety -= 5
            jump day_three_retreat

label day_three_outside:
    scene bg street_bright
    play music "audio/ambient_outdoor.ogg" fadein 1.0
    "The air hits her face. Everything feels too loud, too open."
    "Mara counts to three and steps back inside."
    jump day_three_end

label day_three_chain:
    scene bg door_chain
    "A sliver of outside. Wind, distant traffic, birdsong."
    "It's enough. For now."
    jump day_three_end

label day_three_retreat:
    scene bg bedroom_dim
    "Mara sits back down on the bed. The door stays closed."
    "She tells herself tomorrow will be easier."
    jump day_three_end

label day_three_end:
    jump day_four
