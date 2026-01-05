#!/usr/bin/python3

# Let's see what this weird "def NAME parameters ['->' test]" shit is
# I noticed that this was part of python by reading the grammar file.

class Person:
    def __init__(self, name, age):
        self.name = name
        self.age  = age

def mkdude(name: str, age: int = 69) -> Person:
    p = Person(name, age)
    print('Created person withL name = {0}, age = {1}'.format(name, age))
    return p

p1 = mkdude('Jason', 27)
p2 = mkdude('Boopy')
print(mkdude.__annotations__)
