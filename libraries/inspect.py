#!/usr/bin/python3

import inspect, traceback

def funky(cake, pie, yomama):
    pass

# Signature inspection
sig  = inspect.signature(funky)
args = sig.parameters
print("signature  == %s" % sig)
print("parameters == %s" % args)


def stacky(cake, pie, yomama):
    [print(x) for x in traceback.format_stack()]
    return traceback.extract_stack()

stack = stacky(1,2,3)


