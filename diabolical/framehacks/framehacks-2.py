#!/usr/bin/python3

import sys
import pdb

def get_thing():
    frame = sys._getframe(1)
    thing = frame.f_code.co_consts[-1]
    __import__('IPython').embed()
    return thing


def f():
    a = 1
    b = 'hello'
    c = (12, 3.45)
    x = get_thing()
    return x

    d = "That's right muhfucka."


x = f()
print(x)
