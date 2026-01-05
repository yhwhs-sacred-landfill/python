#!/usr/bin/env python

import os
import psychopy.visual

# Adding a window
myWindow =  psychopy.visual.Window(                                         \
            size=(800, 600), pos=None, color=(0, 0, 0),                     \
            colorSpace='rgb', rgb=None, dkl=None, lms=None, fullscr=None,   \
            allowGUI=None, monitor={}, bitsMode=None, winType=None,         \
            units=None, gamma=None, blendMode='avg', screen=0,              \
            viewScale=None, viewPos=None, viewOri=0.0, waitBlanking=True,   \
            allowStencil=False, stereo=False, name='window1'                \
            )

# Adding a color to the window
new_color = raw_input("What color do you want to make this window?: ")
myWindow.setColor(new_color)
myWindow.flip(); myWindow.flip()

# Adding an image to the window
new_image = raw_input("Let's add an image to the window: ")
myPicture = psychopy.visual.ImageStim(                                      \
            myWindow, image=new_image, mask=None, units='', pos=(0.0, 0.0),      \
            size=None, ori=0.0, color=(1.0, 1.0, 1.0), colorSpace='rgb',    \
            contrast=1.0, opacity=1.0, depth=0, interpolate=False,          \
            flipHoriz=False, flipVert=False, texRes=128, name='',           \
            autoLog=True, maskParams=None                                   \
            )

# This is one way to show an image. Note the order of events:
# (1) We add the picture with myPicture.setAutoDraw(True)
# (2) Calling myWindow.flip() makes the picture appear!
# (3) Unlike the method below this, subsequent flips do not hide the picture.
myPicture.setAutoDraw(True)
myWindow.flip()


# This is another way to show an image. Note the order of events:
# (1) We add the picture with myPicture.draw(win=myWindow)
# (2) The 1st myWindow.flip() makes the picture appear!
# (3) The 2nd myWindow.flip() makes the picture vanish!
# myPicture.draw(win=myWindow)
# raw_input("Press a key to flip the buffer once.")
# myWindow.flip()
# raw_input("Press a key to flip the buffer again.")
# myWindow.flip()

# Closing the window
raw_input("Press enter to kill this window.")
myWindow.close()
