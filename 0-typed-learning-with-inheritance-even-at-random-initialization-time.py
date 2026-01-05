#!/usr/bin/env python3

"""
    Randomly initialize vectors,
    One for each type,
    One for each object,
    And you already possess an incredible amount
    Of explicitly queryable knowledge,
    Even before the first step of gradient descent.
"""

import numpy as np
import jax.numpy as jnp
from jax import jit, grad

THOUGHT_DIM = 1024

def new_thought():
    return jnp.array(np.random.normal(size=[THOUGHT_DIM]))


class Type(type):
    def __new__(meta, name, bases, dct):
        print(f"metaclass creating new type named {name!r} with bases {bases!r}")
        cls = super().__new__(meta, name, bases, dct)
        bases_thoughts = [base.T for base in bases]
        cls.T = sum([new_thought(), *bases_thoughts])
        cls.instances = {}
        return cls

class Object(metaclass=Type):

    """
        An object with a type,
        where the type's properties are learnable,
        and the object's properties are learnable.
    """

    def __init__(self, name):
       self.name = name
       self.t = new_thought()
       print(f"new instance-level thought: {self.name}")
       self.instances[self.name] = self

    def idea(self):
        return self.T + self.t


class Animal(Object):
    pass

class Plant(Object):
    pass

class Environment(Object):
    pass

class Dog(Animal):
   pass

class Cat(Animal):
   pass

class Bunny(Animal):
   pass

class Broccoli(Plant):
    pass

class Tree(Plant):
    pass

class Mountain(Environment):
    pass

class Ocean(Environment):
    pass

class Sky(Environment):
    pass

class VenusFlyTrap(Animal, Tree):
    pass

class Grass(Plant, Environment):
    pass



@jit
def dot(a, b):
    return (a*b).sum()

@jit
def norm(a):
    return jnp.sqrt(dot(a,a))

@jit
def dist(a, b):
    return norm(a - b)

@jit
def unit(a):
    return a/norm(a)

@jit
def project(a, b):
    ub = unit(b)
    return dot(a, ub)*ub

@jit
def reject(a, b):
    return a - project(a, b)

@jit
def cos(a, b):
    return dot(unit(a), unit(b))

def is_instance(obj, cls):
    return cos(obj.T, cls.T)

def compare_individuals(obj1, obj2):
    return cos(obj1.t, obj2.t)

def compare_instances(obj1, obj2):
    return cos(obj1.idea(), obj2.idea())

def compare_types(obj1, obj2):
    return cos(obj1.T, obj2.T)

def compare_types_given(obj1, obj2, cls):
    o1 = reject(obj1.T, cls.T)
    o2 = reject(obj2.T, cls.T)
    return cos(o1, o2)

def compare_individuals_given(obj1, obj2, cls):
    o1 = reject(obj1.t, cls.T)
    o2 = reject(obj2.t, cls.T)
    return cos(o1, o2)

def compare_instances_given(obj1, obj2, cls):
    o1 = reject(obj1.idea(), cls.T)
    o2 = reject(obj2.idea(), cls.T)
    return cos(o1, o2)

def compare_individuals_given_least_base_type(obj1, obj2):
    cls = least_base_type(obj1, obj2)
    return compare_individuals_given(obj1, obj2, cls)

def compare_instances_given_least_base_type(obj1, obj2):
    cls = least_base_type(obj1, obj2)
    return compare_instances_given(obj1, obj2, cls)

def compare_types_given_least_base_type(obj1, obj2):
    cls = least_base_type(obj1, obj2)
    return compare_types_given(obj1, obj2, cls)

def ensure_type(obj):
    if isinstance(obj, type):
        return obj
    else:
        return type(obj)

def least_base_type(obj1, obj2):
    cls1 = ensure_type(obj1)
    cls2 = ensure_type(obj2)
    ts1 = set(cls1.mro())
    ts2 = set(cls2.mro())
    ts = ts1 & ts2
    for t1 in cls1.mro():
        if t1 in ts:
            break
    for t2 in cls2.mro():
        if t2 in ts:
            break
    if t1 in t2.mro():
        return t2
    if t2 in t1.mro():
        return t1
    raise NotImplementedError(f"Think harder")

snoopy   = Dog('snoopy')
scooby   = Dog('scooby')
felix    = Cat('felix')
garfield = Cat('garfield')
bugs     = Bunny('bugs')
roger    = Bunny('roger')
tree1    = Tree('tree1')
tree2    = Tree('tree2')

for Ty in (Object, Animal, Plant, Cat, Dog):
    v = is_instance(snoopy, Ty)
    print(f"is_instance({snoopy.name}, {Ty.__name__}) = {v}")

# snoopy and garfield are similar types because cats and dogs are both animals
compare_types(snoopy, garfield)

# but snoopy and garfield are NOT similar types,
# given the obvious fact that they are both animals
compare_types_given(snoopy, garfield, Animal)

# however, bugs and roger are similar types,
# even given the fact that they are both animals
compare_types_given(bugs, roger, Animal)

# we can compute the least base type by type inference,
# and conclude EVEN FROM RANDOM INITIALIZATIONS that
# bugs and roger are of the exact same type (given the
# least base type they share), but bugs and garfield
# have a type-level similarity of almost exactly zero.
compare_types_given_least_base_type(bugs, roger)

compare_types_given_least_base_type(bugs, garfield)

bluegrass  = Grass('bluegrass')
wheatgrass = Grass('wheatgrass')

# still higher than random, because of multiple inheritance
compare_instances_given(bluegrass, wheatgrass, Plant)

# still higher than random, because of multiple inheritance
compare_instances_given(bluegrass, wheatgrass, Environment)

# now we've considered all the type level similarities we can
compare_instances_given_least_base_type(bluegrass, wheatgrass)
