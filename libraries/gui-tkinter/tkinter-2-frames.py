#This is a simple program demonstrating the 'frame' widgets.frame
#widgets are containers for other widgets.
#frames can be used as a master for a group of widgets which will be
#handled by a geomentry manager.

title='Creating a frame'
from Tkinter import *
root = Tk()

# The appearance of the frame can be modified choosing a relief type and
# applying appropriate bandwidth.

Frame(root,borderwidth=2,relief=SUNKEN).pack(side=LEFT,padx=5,pady=5)
Label(root,text='I am a frame').pack(side=LEFT)

root.title(title)
root.mainloop()