#!/usr/bin/python2

from psychopy import visual, core, event

quitkeys = {'escape', 'q'}

# create a window
win = visual.Window([800, 600], monitor = "testMonitor", units="deg")

#create some stimuli
circle = visual.GratingStim(win=win,mask="circle",size=3,pos=[-4,0],sf=3)
square = visual.GratingStim(win=win,size=2.5,pos=[0,0],sf=10)

# draw the stimuli and update the window
while True:
    circle.setPhase(0.05, '+')
    circle.draw()
    square.draw()
    win.flip()

    keys = event.getKeys()
    if any(key in quitkeys for key in keys): break
    event.clearEvents()

win.close()
core.quit()
