#!/usr/bin/env python2

# We can use Gtk3 in python3 or python2.
# I'll alternate between them to remind myself of that.

import gi.repository.Gtk as Gtk

class MyWindow(Gtk.Window):

    def __init__(self):

        # ILLUSTRATION OF A GENERAL PRINCIPLE:
        # The following two strategies are equivalent
        Gtk.Window.__init__(self)
        self.set_title("Jello, World!")
        # Gtk.Window.__init__(self, title="Jello, World!")

        self.box = Gtk.Box(spacing=25)
        self.add(self.box)

        self.button1 = Gtk.Button(label="Hello")
        self.button1.connect("clicked", self.on_button1_clicked)
        self.box.pack_start(self.button1, True, True, padding=0)

        self.button2 = Gtk.Button(label="Goodbye")
        self.button2.connect("clicked", self.on_button2_clicked)
        self.box.pack_start(self.button2, True, True, padding=0)

    def on_button1_clicked(self, widget):
        print "Hello"

    def on_button2_clicked(self, widget):
        print "Goodbye"

win = MyWindow()
win.connect("delete-event", Gtk.main_quit)
win.show_all()
Gtk.main()
