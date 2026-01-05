#!/usr/bin/python3

"""
    Category Theory in Python

    https://docs.sympy.org/latest/modules/categories.html
"""

import sympy
from sympy import pretty
from sympy import pprint
from sympy import Function
from sympy import FiniteSet
from sympy import symbols
from sympy.simplify import simplify
from sympy.categories import Object
from sympy.categories Category
from sympy.categories Diagram
from sympy.categories NamedMorphism

A = Object("A")
B = Object("B")
C = Object("C")
f = NamedMorphism(A, B, "f")
g = NamedMorphism(B, C, "g")
d = Diagram([f, g])
Cat = Category("Cat", commutative_diagrams = [d])
Cat.commutative_diagrams == FiniteSet(d)
pprint(f)
pprint(d)

# Topoi
A = Object("A")
B = Object("B")
One  = Object("One")
Zero = Object("Zero")
f_AB = NamedMorphism(A, B, "f_AB")
f_BA = NamedMorphism(B, A, "f_BA")
f_A1 = NamedMorphism(A, One, "f_A1")
f_B1 = NamedMorphism(B, One, "f_B1")
f_0A = NamedMorphism(Zero, A, "f_0A")
f_0B = NamedMorphism(Zero, B, "f_0B")
d = Diagram([f_AB, f_BA, f_A1, f_B1, f_0A, f_0B])
Cat = Category("Logic", commutative_diagrams = [d])
assert Cat.commutative_diagrams == FiniteSet(d)

pretty(d.hom(Zero, One))
pretty(d.hom(One, Zero))
pretty(d.hom(B, A))
pretty(d.hom(B, One))
pretty(d.hom(B, One))


A = Object("A")
B = Object("B")
C = Object("C")
f = NamedMorphism(A, B, "f")
g = NamedMorphism(B, C, "g")
d = Diagram([f, g], {g * f: "unique"})
pretty(d)

