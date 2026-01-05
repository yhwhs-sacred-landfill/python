#!/usr/bin/python3

class Object:

    def method(self):
        super(type(self), self).say()
        type(self).__base__.say(self)           # This works too
        type(self).__bases__[0].say(self)       # This works too

        # Using this, we *can* call self's grandparent's implementation
        super(type(self).__base__, self).say()
        # Using this, we *can* call self's default implementation
        self.say()
        # Let's call them all
        type(self).say(self)
        type(self).__base__.say(self)
        type(self).__base__.__base__.say(self)

    def say(self):
        print("You found the implementation in Object")

class Animal(Object):

    def say(self):
        print("This is how super() *really* works!")

class Caterpillar(Animal):

    def say(self):
        print("You found the implementation in Caterpillar")


fido = Caterpillar()
fido.method()

# fido.method() resolves to Object.method.
# Object.method contains super(type(self), self)
# Remember: super doesn't mean "go up."
# It means: go up *from your children*
# So super(type(self), self) kind of acts like an Animal instance.
# As such, this calls the say implementation in *Animal*!
