#!/usr/bin/env python3

# We can use Gtk3 in python3 or python2.
# I'll alternate between them to remind myself of that.

import gi.repository.Gtk as Gtk
import os

class MyWindow(Gtk.Window):

    def __init__(self):
        Gtk.Window.__init__(self, title="Hello World")
        self.button = Gtk.Button(label="Click Here")
        self.button.connect("clicked", self.on_button_clicked)
        self.add(self.button)

    def on_button_clicked(self, widget):
        print("Hello World!")
        os.system("fortune -a hitchhiker | xcowsay")

win = MyWindow()
win.connect("delete-event", Gtk.main_quit)
win.show_all()
Gtk.main()
