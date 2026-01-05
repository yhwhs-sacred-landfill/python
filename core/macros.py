#!/usr/bin/python3

# Macros!
class Macro(str):
    def __str__(self): return eval(self)

__func__ = Macro("__import__('traceback').extract_stack()[-3][2]")
__file__ = Macro("__import__('traceback').extract_stack()[-2][0]")

def test_macros():
    print("__func__ = %s" % __func__)
    print("__file__ = %s" % __file__)
test_macros()
