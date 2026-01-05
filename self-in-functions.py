#!/usr/bin/python3

def introspective(func):
    self = func
    def wrapped(*args, **kwargs):
        func(self, *args, **kwargs)
    for attr in dir(func):
        try: setattr(wrapped, attr, getattr(func, attr))
        except: pass
    return wrapped

@introspective
def funky(self, arg, kwd = None):
    """This is a docstring"""
    print("self.__name__: %s"  % self.__name__)
    print("self.__dict__:  %s" % self.__dict__)
    print("self.__doc__:  %s"  % self.__doc__)

funky(1)

