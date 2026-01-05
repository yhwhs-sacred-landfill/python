#!/usr/bin/python3

# NOTE: The beginning of this file is mostly tricks using list comprehensions
# After that, things start to get much more interesting...  :)

# Doing three nested "for" loops in one line using a list comprehension.
_=[print(*triple) for triple in __import__("itertools").product('abc','123','ABC')]


# Executing commands using exec, list comprehension, and string formatting.
_=[exec(cmd) for cmd in ['import os'] + ['os.system("%s yobitch!")' % x for x in ('cowsay','xcowsay')]]


# Doing a simple 'if-else' inside a list comprehension using a boolean-keyed dictionary.
# See below for a much better way to do this using python's syntax for
# conditional *expressions,* as opposed to the more standard conditional *statements* 
# (which require multiple lines, proper whitespace, etc.)
[{0:'a'*(i+3),1:'b'*(i+1)}[i] for i in (0,0,1,0,1,1,0,0,0,1,0)]


# Much more dynamic if-else using list-comprehensions:
# Squaring odd numbers and halving evens with bool-keyed dictionaries!
[{True:i**2,False:i//2}[i%2] for i in range(10)] # The // is int division


# We can even log what happened and format the results!
[{True:'(**2):%s'%(i**2),False:'(/2):%s'%(i/2)}[i%2] for i in range(10)]


# Update: The above two examples can be done much more cleanly, using
# python's version of C's "expr ? A : B" syntax
[i**2 if i%2 else i//2 for i in range(10)]


# Update: A minor modification of the above allows us to perform:
# (a) an if-else decision, 
# (b) a map operation, and 
# (c) a filter operation,
# all in a single line of code! Take that, Java!
[i**2 if i%2 else i//2 for i in range(10) if i != 7]


# We can also add an explicit map operation, just to be a dick.
# At this point, the code has become completely retarded...
[i**2 if i%2 else i//2 for i in map(lambda x:x**2,range(10)) if i!=7]


# Puzzle (Old): Why does this behave so weird?
# Note: Not solved, but found syntax to do this better. Now used extensively throughout this file.
# It hangs until I hit ^C, at which point it 
# executes *both* commands for every number in range(10)!
_=[{0:print(i), 1:exec('__import__("os").system("cowsay %s");\n' % i)}[i%2] for i in range(10)]

# This does the thing that "should have" happened in the example above
_=[exec('__import__("os").system("cowsay %s");\n' % i) if i%2 else print(i) for i in range(10)]


# Using conditional expressions inside list comprehensions to
# perform IO, or more generally, call functions with side-effects
# The resulting list is full of values we don't care about, so
# we can simply discard it by not assigning it to a name.
[print('num: %s'%x) if x%2 else __import__("os").system('echo xxx: %s'%x) for x in range(10) if x!=7]

# Same as above, if we don't want to do anything when x is even
[print('num: %s'%x) if x%2 else None for x in range(10) if x!=7]

# Same as above, but lets us determine what happened for each element after the fact
[print('num: %s'%x) if x%2 else NotImplemented for x in range(10) if x!=7]


# A crazy use of python's ability to do things at runtime.
# with reflection, creating the class object itself at runtime
# In this example:
# (1) type(classname, parents, dictionary) is called to create a class 
#     object with a method named "h"
# (2) This class object is "called" to create an instance of the class 
#     (this instance is referred to as "inst" below)
# (3) getattr(inst, "h") is called to retrieve the method "h" from the 
#     class we created in step (1)
# (4) The method retrieved in step (3) is called, which causes the 
#     string "It worked!" to be printed to the screen.
getattr(type("",(),dict(h=lambda s:print("It worked!")))(),"h")()


# I love this shit. This is also in its own file, somewhere else.
# I made this when I was on painkillers after surgery.
[
                                                 (lambda
                                                __import__,
                                                __invert__,
                                                __loader__,
                                                _,___,____,
                                                :#%#%#%#%#:
                                            +0**+0
                                        if +1**+1
                                    else False)
                                if not~(666**69%2)
                            else print(x if x+
                          x+x else fuckoff and die)
                        for x in [getattr(
                    type(type(type)(type(type(
                type(type)(type(type(type(type)
        )(type(type)(   type   (type)(type)(
        type(repr(str()), (type('',(),{}),),
        {'x':str(str().__str__().__str__(
        ).__str__().__str__()).join([]+[]+[chr((
        x**(1//1//1/2)).__int__()) for x in[
        5329, 13456, 2**10, 14161, 12321, 
        12996, 11449, 10201, 10**4]])})()
        )())())())(             ))())())(
            )                       )
            (                       )
            )                       (
            )         ,  'x'        )
            ]                       ]


# Metaclass one-liner
type('',(type,),dict(__new__ = lambda c,n,b,d: type.__new__(c,n,b,d)))('',(),dict(x='yobitch!'))().x

# Even better: A metaclass with a (sort of) nontrivial __new__
type('',(type,),dict(__new__=lambda c,n,b,d: type.__new__(c,n,b,d) if not print("In metaclass's __new__") else None))('',(),dict(x='yobitch!'))().x
