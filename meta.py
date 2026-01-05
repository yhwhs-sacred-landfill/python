#!/usr/bin/env python3

from collections import OrderedDict

from weakref import WeakKeyDictionary

class Descriptor:

    def __init__(self):
        self.dictionary = WeakKeyDictionary()

    def __get__(self, instance, objtype):
        return self.dictionary[instance]

    def __set__(self, instance, value):
        self.dictionary[instance] = value


class OrderedClass(type):

    """ This metaclass uses an OrderedDict as the namespace
        in which the code block of the class body is executed,
        instead of a normal dictionary. This allows classes
        to define complex data types very simply, by keeping
        track of an ordered set of descriptors that define
        the semantics and behavior of each field in the
        data model, and allowing new classes to be defined
        simply by stating what they contain. This sounds
        complicated at first, but it turns out to make
        problems involving inherently complex datatypes
        significantly simpler.

        Tl;dr: This is what Django does.
    """

    @classmethod
    def __prepare__(cls, name, bases):
        return OrderedDict()

    def __new__(cls, name, bases, dict):
        fields = [key for key, val in dict.items()
                      if isinstance(val, Descriptor)]

        dict['__descriptors__'] = fields

        return super().__new__(cls, name, bases, dict)


class DictlikeClass(type):

    """ This metaclass lets users of its instances
        type either myclass['attr'] or myclass.attr,
        and allow us to implement that behavior without
        having to make myclass an "instance" of itself.
        Why?... Cuz thug life. That's why. :P
    """

    def __getitem__(cls, item):
            return getattr(cls, item)


