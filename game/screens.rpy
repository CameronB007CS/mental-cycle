# Mental Cycle — Screen Definitions
# Phone/text message overlay interface

screen phone_interface(sender, message):
    frame:
        xalign 0.5
        yalign 0.8
        xsize 400
        ysize 120
        background "#1a1a1a"
        padding (20, 20)
        vbox:
            text sender color "#7ec8e3" size 18
            text message color "#ffffff" size 16
