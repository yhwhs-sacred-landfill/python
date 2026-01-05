#!/usr/bin/python2

import pyglet
from pyglet.gl import *

win = pyglet.window.Window()
 
@win.event
def on_draw():
    # Clear buffers
    glClear(GL_COLOR_BUFFER_BIT)

    # Draw some points
    # glBegin(GL_POINTS)
    # glVertex2i(50, 50)    # glVertex2i := Define a vertex by 2 integers
    # glVertex2i(75, 100)   # Can also use 3i, 2f, or 3f :)
    # glVertex2i(100, 150)

    # Draw two lines
    # glBegin(GL_LINES)
    # glVertex2i(50, 50)
    # glVertex2i(75, 100)
    # glVertex2i(100, 150)
    # glVertex2i(200, 200)

    # Draw two connected lines
    # glBegin(GL_LINE_STRIP)
    # glVertex2i(50, 50)
    # glVertex2i(75, 100)
    # glVertex2i(100, 150)
    # glVertex2i(200, 200)

    # Draw a looped set of lines
    # glBegin(GL_LINE_LOOP)
    # glVertex2i(50, 50)
    # glVertex2i(75, 100)
    # glVertex2i(100, 150)
    # glVertex2i(200, 200)

    # Draw a polygon, & draw outlines only
    # glPolygonMode(GL_FRONT_AND_BACK, GL_LINE)
    # glBegin(GL_TRIANGLES)
    # glVertex2i(50, 50)
    # glVertex2i(75, 100)
    # glVertex2i(200, 200)

    # Draw a triangle fan
    # glPolygonMode(GL_FRONT_AND_BACK, GL_LINE)
    # glBegin(GL_TRIANGLE_FAN)
    # glVertex2i(200, 200)
    # glVertex2i(200, 300)
    # glVertex2i(250, 250)
    # glVertex2i(300, 200)
    # glVertex2i(250, 150)
    # glVertex2i(200, 100)

    # Draw a strip of triangles
    glPolygonMode(GL_FRONT_AND_BACK, GL_LINE)
    glBegin(GL_TRIANGLE_STRIP)
    glVertex2i(50, 50)
    glVertex2i(75, 100)
    glVertex2i(200, 200)
    glVertex2i(50, 250)
    glVertex2i(50, 50)

    glEnd()
    # win.clear()
 
pyglet.app.run()
