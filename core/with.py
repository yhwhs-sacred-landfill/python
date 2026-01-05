#!/usr/bin/python3

# The with statement: It's more general than it seems!

# Here's the way everyone tells you to use it in tutorials
with open('/etc/passwd', 'r') as fp:
    # Do some dumb shit
    c = fp.read(1)
    while c != '':
        #if c not in ':/x': __import__("sys").stdout.write(c)
        c = fp.read(1)


# It's actually much cooler than that!
# When the "with" statement is executed, Python evaluates the expression, 
# calls the __enter__ method on the resulting value (which is called a 
# "context guard"), and assigns whatever __enter__ returns to the variable 
# given by as. Python will then execute the code body, and no matter what
# happens in that code, call the guard object's __exit__ method.

# As an extra bonus, the __exit__ method can look at the exception, if 
# any, and suppress it or act on it as necessary. To suppress the 
# exception, just return a true value. For example, the following 
# __exit__ method swallows any TypeError, but lets all other exceptions 
# through:
# def __exit__(self, type, value, traceback):
#     return isinstance(value, TypeError)

# Note: For files, __enter__ returns self, b/c f.__enter__() is f == True
# Also: __exit__ includes self.close(), b/c calling f.__exit__() switches
# f.closed from False to True

# Alright! So using "with," we can do things like this...

class Dude(object):

    def __enter__(self):
        print("In __enter__")
        return self

    def __init__(self, name):
        print("In __init__")
        self.name = name

    def __exit__(self, type, value: Exception, traceback)   \
        -> "Bool: Mask exception (True), or let it pass (False)":
        # value: An exception object, or None if we finished successfully
        # type: The type of that exception (e.g., NameError)
        # traceback: The traceback object
        # return True to mask the exception
        # return False to let it pass
        print("\b\bIn __exit__")
        if value is not None:
            print("Value is an Exception of type:", type.__name__)
            print("Fuckup at line number", traceback.tb_frame.f_lineno)
        else:
            print("No exceptions. Everything went smoothly.")
        return True

import time, random
with Dude('Jason') as me:
    me.age = 27
    me.sex = 'm'
    time.sleep(1)
    if random.randint(0,1):
        print("Coin flip says: We fucked up")
        mo.name = 'Boop'
    print("Coin flip says: All is well")
    
