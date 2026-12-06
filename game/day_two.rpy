# Mental Cycle — Day 2

label day_two:
    scene bg bedroom_dim
    play music "audio/ambient_indoor.ogg" fadein 1.0

    "Mara woke up later than usual. The apartment feels smaller today."
    "Her phone buzzes. A message from Danny."

    menu:
        "Read the message":
            $ spoke_to_danny = True
            $ anxiety -= 5
            jump day_two_danny
        "Leave it for now":
            $ anxiety += 10
            jump day_two_ignore

label day_two_danny:
    "Danny: hey, haven't heard from you in a bit. you doing okay?"
    
    menu:
        "Reply honestly":
            $ anxiety -= 5
            "Mara: not really. it's been a weird week."
            "Danny: i'm here if you need. no pressure."
            jump day_two_end
        "Reply with something vague":
            $ anxiety += 5
            "Mara: yeah all good, just busy"
            "She puts the phone face down."
            jump day_two_end

label day_two_ignore:
    "The notification stays on the screen. Mara stares at the ceiling instead."
    jump day_two_end

label day_two_end:
    jump day_three
