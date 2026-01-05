#!/usr/bin/env python2

# Some APIs used below
# def pack_start(child, expand=True, fill=True, padding=0)
# gtk.Button(label=None, stock=None, use_underline=True)

import pygtk
import gtk

class JasonProgram:

    def __init__(self):

        # gtk.Window makes an emtpy window
        mainwindow = gtk.Window(gtk.WINDOW_TOPLEVEL)
        mainwindow.set_size_request(500, 350)
        mainwindow.set_border_width(10)
        mainwindow.set_title("A winning title")
        mainwindow.connect("delete_event", lambda w,e: gtk.main_quit())

        # gtk.Vbox makes a vertical shelf
        # It seems to expand every time we add something to it.
        vbox = gtk.VBox(homogeneous=False, spacing=0) 	#Make a shelf
        mainwindow.add(vbox)							#Put in window
        vbox.show()										#Show the shelf

        # gtk.Label makes a label
        label = gtk.Label("A wonderful application")	# Make a label
        label.show()									# Show the label
        vbox.pack_start(child=label, expand=True, fill=False, padding=0)
        
        # gtk.Button makes a button
        button = gtk.Button(stock="I'm a close button")
        button.connect("clicked", lambda w: gtk.main_quit())
        vbox.pack_start(child=button, expand=True, fill=True, padding=0)
        button.show()

 
        mainwindow.show()

        return

def main():
    gtk.main()
    return 0

if __name__ == "__main__":
    JasonProgram()
    main()

