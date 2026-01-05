#!/usr/bin/python3

# FROM: http://en.wikipedia.org/wiki/Reflection_(computer_programming)
# In computer science, reflection is the ability of a computer program to
# examine and modify the structure and behavior (specifically the values, 
# meta-data, properties and functions) of the program at runtime.

class Foo:
    def hello(self): print("Hardy har har!")


# Without reflection
obj = Foo()
obj.hello()

# With reflection
obj = globals()["Foo"]()
getattr(obj, "hello")()

# With reflection, all at once
getattr(globals()["Foo"](), "hello")()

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

# Absolute fucking madness! The same thing without typing "Foo" or "hello"
getattr(globals()[dir()[0]](), dir(globals()[dir()[0]]())[-1])()

# Same madness as above, but feels safer somehow (b/c of the sorted calls)
getattr(globals()[sorted(dir())[0]](), 
    sorted(dir(globals()[sorted(dir())[0]]()))[-1])()

# Obfuscated as fuck... just for funzies ;)
getattr(
globals(
)[
sorted(
dir(
))[
0]](
),sorted(
dir(
globals(
)[
sorted(
dir(
))[
0
]](
)))
[
-1
])(
)












