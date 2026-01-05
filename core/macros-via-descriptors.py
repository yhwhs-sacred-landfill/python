#!/usr/bin/python3

import os

class macro:
    """ A descriptor defining a macro-like object """
    def __init__(self, cmd): self.cmd = cmd
    def __get__(self, obj, type=None): return eval(self.cmd)

class macros:
    """ Macros have to be class attributes for this hack to work """
    cow   = macro("os.system('cowsay Gotcha bitch!')")
    func  = macro("__import__('traceback').extract_stack()[-3][2]")
    debug = macro("print('[*] In %s' % " + \
                  "__import__('traceback').extract_stack()[-3][2])")

# Here's how we can use our macros:
macros.cow

# We can add them dynamically
macros.cow2 = macro("os.system('cowsay -f satanic Hey there')")
macros.cow2

# And we can define a func macro that works inside and out of functions
macros.debug
def myfunc():
    def innerfunc():
        macros.debug
    macros.debug
    innerfunc()

myfunc()
(lambda: macros.debug)()
