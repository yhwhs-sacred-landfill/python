#!/usr/bin/python3

class decorator_class(object):

    def __init__(self, arg):
        # This method is called in the decorator expression
        self.arg = arg
        print("In decorator's init, with arg =", self.arg)

    def __call__(self, function):
        # This method is called to do the job
        print("In decorator's call, with arg =", self.arg)
        return function

deco_instance = decorator_class('foo')

@deco_instance
def function(*args, **kwargs):
    print("In function, with args = %s and kwargs = %s" % (args, kwargs))

function()


### A MORE USEFUL EXAMPLE ###

class replacing_decorator_class(object):

    def __init__(self, arg):
        # This method is called in the decorator expression
        self.arg = arg
        print("In decorator's init, with arg =", self.arg)

    def __call__(self, function):
        # This method is called to do the job
        def wrapped(*args, **kwargs):
            print("In decorator's call, with arg =", self.arg)
            function(*args, **kwargs)
        return wrapped


deco_instance = replacing_decorator_class('foo')

@deco_instance
def function(*args, **kwargs):
    print("In function, with args = %s and kwargs = %s" % (args, kwargs))

function(11, 12, x = 'cake', y = 'beep')


### ONE MORE FOR FUN ###

class yet_another_decorator_class(object):

    def __init__(self, arg):
        # This method is called in the decorator expression
        self.arg = arg
        print("In decorator's init, with arg =", self.arg)

    def __call__(self, function):
        # This method is called to do the job
        print("In decorator's call, with arg =", self.arg)
        self.function = function
        return self.wrapper

    def wrapper(self, *args, **kwargs):
        print("In wrapper, with args = %s, kwargs = %s", args, kwargs)
        # Note: function (downstiars) returns None, so these are the same
        self.function(*args, **kwargs)
        # return self.function(*args, **kwargs)



deco_instance = yet_another_decorator_class('foo')

@deco_instance
def function(*args, **kwargs):
    print("In function, with args = %s and kwargs = %s" % (args, kwargs))

function(11, 12, x = 'cake', y = 'beep')
