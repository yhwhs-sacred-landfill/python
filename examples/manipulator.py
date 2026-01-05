#!/usr/bin/python3 -B

def usefulfunction():
    print("Avogadro's number is: N")
    harakiri()

def harakiri():
    try:
        sys.modules['manipulator'] = None
        print("Module manipulator successfully deported itself!")
    except: 
        print("Module manipulator failed to deport itself")

def insult():
    print("Yo mama so fat, she be like, fuckin fat!")

import sys
sys.modules['haha'] = insult
sys.modules['var']  = 69
sys.modules['wtf']  = [0,1,2,3,4,5,6]

