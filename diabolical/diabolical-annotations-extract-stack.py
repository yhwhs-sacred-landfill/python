#!/usr/bin/python3

import traceback

def funky(x: "hi" = 42, y: 1 = 2) -> "this function returns its own annotations":

    funcname = traceback.extract_stack()[-1].name
    print("In a function named {0}".format(funcname))

    annotations = globals()[funcname].__annotations__
    print("Current function's annotations:")
    [print(" * %s : %s" % (k,v)) for k,v in annotations.items()]

    return annotations

funky()
