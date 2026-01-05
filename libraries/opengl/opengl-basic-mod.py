#!/usr/bin/python2

from __future__ import division
from math import sin, cos
import os
import pyglet
from pyglet.gl import *

win = pyglet.window.Window(resizable = True)
win.height = 600
win.width  = 600

def s(t):
    return 100*sin(t/100)

def c(t):
    return 100*cos(t/100)

global t
t = 0

@win.event
def on_draw():
    # Clear buffers
    glClear(GL_COLOR_BUFFER_BIT)
    global t

    # Draw a strip of triangles
    glPolygonMode(GL_FRONT_AND_BACK, GL_LINE)
    glBegin(GL_TRIANGLE_STRIP)
    S = s(t)
    C = c(t)
    glVertex2f(150+C+S, 150+S)
    glVertex2f(175+C, 200+S)
    glVertex2f(300+C, 300+S)
    glVertex2f(150+C, 350+S)
    glVertex2f(150+C+S, 150+S)
    t += 1

    glEnd()
    # win.clear()
 
pyglet.app.run()
