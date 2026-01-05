#!/usr/bin/python3

def acceptinglogger(n):
    # globvar could have gone here, too
    def deco(f):
        globvar = 0
        def wrapped(*args, **kwargs):
            wrapped.__name__ = "buttsauce"
            arglist = ", ".join([str(x) for x in args])
            logmsg  = "Calling %s with args: " % (f.__name__)
            for arg in arglist: logmsg += arg
            print(logmsg)
            print("Our decorator-generator received argument:", n)
            nonlocal globvar
            globvar += 1
            print("globvar = %s" % (globvar))
            f(69, *args, **kwargs)
        return wrapped
        wrapped.num = n
    return deco


def logger(f):
    def wrapped(*args, **kwargs):
        arglist = ", ".join([str(x) for x in args])
        logmsg  = "Calling %s with args: " % (f.__name__)
        for arg in arglist: logmsg += arg
        print(logmsg)
        f(*args, **kwargs)
    return wrapped


def funky(*xs): print("Yo mama = "+", ".join([str(x) for x in xs])+"\n")

@logger
def bunky(*xs): return funky(*xs)

@acceptinglogger(666)
def hunky(*xs): return funky(*xs)

# Calling the most basic one
funky(0, 0, 0)

# Just incrementing the globvar attribute, to see its effects later.
hunky(1, 2, 3)
acceptinglogger(888)(hunky)(4, 5, 6, 7) # Note: globvar++ occurs inside!
hunky(8, 9, 0xa, 0xb, 0xc)


### These should be the same as each other ###
print("%s\nThese should be the same\n" % (30*'\u25bc'))
logger(funky)(1,2,3)
bunky(1,2,3)
print("Those should be the same\n%s\n\n" % (30*'\u25b2'))


### These should be the same as each other, too ###
disclaim = "(except for globvar & funcname)"
print("%s\nThese should be the same\n%s\n" % (30*'\u25bc', disclaim))
acceptinglogger(666)(funky)(5,6,7,8,9)
hunky(5,6,7,8,9)
print("Those should be the same\n%s" % (30*'\u25b2'))


