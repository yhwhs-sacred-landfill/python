#!/usr/bin/env python2

# We can use Gtk3 in python3 or python2.
# I'll alternate between them to remind myself of that.

import gi.repository.Gtk as Gtk
import os, sys

class GridWindow(Gtk.Window):

    def __init__(self):
        Gtk.Window.__init__(self, title="Grid Example")

        grid = Gtk.Grid()
        self.add(grid)

        button1 = Gtk.Button(label="Cowhiker")
        button1.connect("clicked", 
                        self.cowhiker)
        button2 = Gtk.Button(label="Terminal")
        button2.connect("clicked", 
                        lambda w: os.system('gnome-terminal'))
        button3 = Gtk.Button(label="File Manager")
        button3.connect("clicked", 
                        lambda w: os.system('nemo'))
        button4 = Gtk.Button(label="Notes")
        button4.connect("clicked", 
                        lambda w: os.system('cherrytree &> /dev/null'))
        button5 = Gtk.Button(label="Gtk.main_quit")
        button5.connect("clicked", 
                        Gtk.main_quit)
        button6 = Gtk.Button(label="sys.exit()")
        button6.connect("clicked", 
                        lambda w: sys.exit())

        grid.add(button1)
        grid.attach(button2, 1, 0, 2, 1)
        grid.attach_next_to(button3, button1, Gtk.PositionType.BOTTOM, 1, 2)
        grid.attach_next_to(button4, button3, Gtk.PositionType.RIGHT, 2, 1)
        grid.attach(button5, 1, 2, 1, 1)
        grid.attach_next_to(button6, button5, Gtk.PositionType.RIGHT, 1, 1)

    def cowhiker(self, widget):
        # print("Hello World!")
        os.system("fortune -a hitchhiker | xcowsay")

win = GridWindow()
win.connect("delete-event", Gtk.main_quit)
win.show_all()
Gtk.main()
