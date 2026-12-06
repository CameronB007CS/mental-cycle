# Mental Cycle — Audio Manager
# Ambient audio shifts based on anxiety thresholds

label update_audio:
    if anxiety >= 80:
        play music "audio/ambient_critical.ogg" fadein 2.0
    elif anxiety >= 60:
        play music "audio/ambient_tense.ogg" fadein 2.0
    elif anxiety >= 40:
        play music "audio/ambient_uneasy.ogg" fadein 2.0
    else:
        play music "audio/ambient_indoor.ogg" fadein 2.0
    return
