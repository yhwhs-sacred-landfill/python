#!/usr/bin/env python3

import Xlib
from Xlib.display import Display

def printWindowHierarchy(window, indent):
    children = window.query_tree().children
    for w in children:
        print(indent, window.get_wm_class())
        printWindowHierarchy(w, indent+'-')

display = Xlib.display.Display()
root = display.screen().root
printWindowHierarchy(root, '-')

[w.get_wm_class() for w in root.query_tree().children]
