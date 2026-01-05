#!/usr/bin/python3

class C:

    def __new__(cls):
        print("In __new__")
        cls.name = 'cake'
        return object.__new__(cls)

    def __init__(self):
        print("In __init__")
        self.game = "cockfighting"

c = C()
print(c.name)
print(c.game)
