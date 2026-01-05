#!/usr/bin/env python2

# Some APIs used below
# def pack_start(child, expand=True, fill=True, padding=0)
# gtk.Button(label=None, stock=None, use_underline=True)

import pygtk	# The program seems to work without this line, but it was suggested.
import gtk

class MyProgram:

    def __init__(self):

        # gtk.Window makes an emtpy window
        mainwindow = gtk.Window(gtk.WINDOW_TOPLEVEL)
        mainwindow.set_size_request(500, 350)
        mainwindow.set_border_width(10)
        mainwindow.set_title("A winning title")
        mainwindow.connect("delete_event", lambda w,e: gtk.main_quit())


        # gtk.VBox makes a vertical shelf
        # It seems to expand every time we add something to it.
        vbox = gtk.VBox(homogeneous=False, spacing=0) 	#Make a shelf
        mainwindow.add(vbox)							#Put in window
        vbox.show()										#Show the shelf


        # gtk.Label makes a label
        label = gtk.Label("A wonderful application")	# Make a label
        label.show()									# Show the label
        vbox.pack_start(child=label, expand=True, fill=False, padding=0)
        

        # gtk.HBox makes a horizontal shelf. We'll put one inside a single VBox slot
        hbox_close = gtk.HBox(homogeneous=False, spacing=0)
        # (1) Make a gtk.Label, (2) Pack it into gtk.HBox, & (3) Make it visible.
        label_close = gtk.Label("Pressing this button kills me.")
        hbox_close.pack_start(child=label_close, expand=True, fill=True, padding=0)
        label_close.show()
        # (1) Make a gtk.Button, (2) Make it do something, 
        # (3) Pack it into a gtk.HBox, (4) Make it visible.
        button_close = gtk.Button(stock="I'm a close button")
        button_close.connect("clicked", lambda w: gtk.main_quit())
        hbox_close.pack_start(child=button_close, expand=True, fill=True, padding=0)
        button_close.show()     
        # Finally, put the HBox into a VBox slot and make everything visible.
        hbox_close.show()		# Show the entire HBox.
        vbox.add(hbox_close)	# Put HBox in a VBox slot. vbox.pack_start works too
        mainwindow.show()		# Show everything.

        return

def main():
    gtk.main()
    return 0

if __name__ == "__main__":
    MyProgram()
    main()

