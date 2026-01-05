#!/usr/bin/env python3

# We can use Gtk3 in python3 or python2.
# I'll alternate between them to remind myself of that.

import gi.repository.Gtk as Gtk

class GridWindow(Gtk.Window):

    def __init__(self):
        Gtk.Window.__init__(self, title="Grid Example")

        grid = Gtk.Grid()
        self.add(grid)

        button1 = Gtk.Button(label="Button 1")
        button2 = Gtk.Button(label="Button 2")
        button3 = Gtk.Button(label="Button 3")
        button4 = Gtk.Button(label="Button 4")
        button5 = Gtk.Button(label="Button 5")
        button6 = Gtk.Button(label="Button 6")

        grid.add(button1)
        grid.attach(button2, left=1, top=0, width=2, height=1) # Think i,j indices
        grid.attach_next_to(button3, button1, Gtk.PositionType.BOTTOM, width=1, height=2)
        grid.attach_next_to(button4, button3, Gtk.PositionType.RIGHT, width=2, height=1)
        grid.attach(button5, left=1, top=2, width=1, height=1)
        grid.attach_next_to(button6, button5, Gtk.PositionType.RIGHT, width=1, height=1)

win = GridWindow()
win.connect("delete-event", Gtk.main_quit)
win.show_all()
Gtk.main()
