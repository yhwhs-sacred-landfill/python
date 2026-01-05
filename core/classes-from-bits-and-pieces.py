#!/usr/bin/python3

# All sorts of fuckery, basically centered around building a class
# definition using nothing but functions defined elsewhere.

# Note: I assume the following problem arises from Python's rules for
# name-mangling. I've named the external functions that are later 
# assigned to the class's attributes using the form __blah_person__.
# As it stands
# This works: __blah_person__
# This works:   blah_person
# This fails: __blah_person

def __init_person__(self, name = "Fuck", age = 0, phone = '452-7897'):
    print("Now in __init__ (name = %s)" % name)
    self.name = name
    self.age  = age
    self.phone  = phone

def __repr_person__(self):
    print("Now in __repr__")
    return "Person: (name = %s, age  = %s)" % (self.name, self.age)

def __entr_person__(self):
    print("Now in __enter__")
    self.bitches = [Person('Slanti')] if self.name == 'Jason' else []
    return self

def __exit_person__(self, type, value, traceback):
    print("Now in __exit__")
    if type == ZeroDivisionError:
        print("Nigga, there ain't nothin wrong with dividin by zero!")
    print("When %s died, his bitches included: %s" \
        % (self.name, ", ".join([b.name for b in self.bitches])))
    return True

def __call_person__(self):
    if hasattr(self, 'phone'): return self.phone
    else:                      return 'No phone number'

class Person(object):
    __init__    = __init_person__
    __repr__    = __repr_person__
    __str__     = __repr_person__
    __enter__   = __entr_person__
    __exit__    = __exit_person__
    __call__    = __call_person__


with Person('Jason', 27) as p:
    print(p)
    print("We can call %s using: %s" % (p.name, p()))
    print(1/0)
