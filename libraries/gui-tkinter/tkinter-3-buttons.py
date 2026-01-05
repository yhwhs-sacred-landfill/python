#This is a simple program which creates buttons.

import Tkinter
from Tkinter import *
root =Tk()
root.title('Button')
Label(text='I am a button').pack(pady=15)

#Button are labels that react to mouse and keyboard events.
#in this case the button is packed to be at the bottom of the root or
#toplevel widget.

Button( text = 'Button').pack(side=BOTTOM)
root.mainloop()


