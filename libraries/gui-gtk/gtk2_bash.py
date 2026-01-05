#!/usr/bin/env python2

import gtk
import os

class MyProgram:

    def __init__(self):

        mainwindow = gtk.Window(gtk.WINDOW_TOPLEVEL)
        mainwindow.set_size_request(500, 350)
        mainwindow.set_border_width(10)
        mainwindow.set_title("A winning title")
        mainwindow.connect("delete_event", lambda w,e: gtk.main_quit())
        self.mainwindow = mainwindow

        # gtk.VBox makes an expandable vertical shelf.
        vbox = gtk.VBox(homogeneous=True, spacing=0)   
        mainwindow.add(vbox)    
        vbox.show() 


        # gtk.Label makes a label. 
        # Calling vbox.pack_start inserts it into top slot
        label = gtk.Label("A wonderful application")    
        label.show()
        vbox.pack_start(child=label, expand=False, fill=False, padding=0)
        

        # gtk.HBox makes a horizontal shelf.
        hbox = gtk.HBox(homogeneous=False, spacing=0)
 

        # gtk.Button makes a button.
        button_cow = gtk.Button(stock="Summon a cowhiker")
        button_cow.connect("clicked", lambda w: os.system('./gtk2_bash_helper cow'))
        hbox.pack_start(child=button_cow, expand=True, fill=True, padding=0)
        button_cow.show()

        # gtk.Button makes a button.
        button_trash = gtk.Button(stock="Empty your trash")
        button_trash.connect("clicked", lambda w: os.system('./gtk2_bash_helper trash'))
        hbox.pack_start(child=button_trash, expand=True, fill=True, padding=0)
        button_trash.show()

        # gtk.Button makes a button.
        button_mouse = gtk.Button(stock="Move the mouse")
        button_mouse.connect("clicked", lambda w: os.system('xdotool mousemove 700 50'))
        hbox.pack_start(child=button_mouse, expand=True, fill=True, padding=0)
        button_mouse.show()

        # gtk.Button makes a button.
        button_title = gtk.Button(stock="Change Title")
        button_title.connect("clicked", lambda w: self.changeTitle())
        # lambda w: gtk.Window.set_title(mainwindow,"Woohoo!")
        hbox.pack_start(child=button_title, expand=True, fill=True, padding=0)
        button_title.show()

        # Finally, put the HBox into a VBox slot and show everything
        hbox.show()
        vbox.add(hbox)
        mainwindow.show()

        return

    def changeTitle(self):
        if gtk.Window.get_title(self.mainwindow) == "A winning title":
            gtk.Window.set_title(self.mainwindow,"Woohoo!")
        elif gtk.Window.get_title(self.mainwindow) == "Woohoo!":
            gtk.Window.set_title(self.mainwindow,"A winning title")

def main():
    gtk.main()
    return 0

if __name__ == "__main__":
    MyProgram()
    main()

