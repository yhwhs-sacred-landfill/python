#!/usr/bin/python3

from abc import ABCMeta

class Sized(metaclass=ABCMeta):

    @classmethod
    def __subclasshook__(cls1, cls2):
        """ The magic method `__subclasshook__` will only execute
            on classes whose metaclass is ABCMeta.

            Also note, when we intercept a call of the form
            issubclass(A, B), we have to ask the class *B*
            whether class A is a subclass of itself. This is
            the reason for what might seem like a reversal
            of the typical argument order. Whereas normally
            `self` (or one's own class, for class methods)
            comes first, in this case issubclass(A, B) will
            call ABCMeta.__subclasshook__(B, A)
        """
        print(f'__subclasshook__({cls1.__name__}, {cls2.__name__})')
        if cls1 is Sized:
            if any("__len__" in B.__dict__ for B in cls2.__mro__):
                return True
        return NotImplemented


class A:
    pass

class B:
    def __len__(self):
        return 0

class C(B):
    pass

class D(A, B):
    pass

class E(B, A):
    pass

F = type('F', (), {'__len__': None})

for cls in ('A', 'B', 'C', 'D', 'E', 'F'):
    print(f'{code}:', eval(code))
    code = f'issubclass({cls}, Sized)'
    print()

