#!/usr/bin/python3

# Because AlmostFunction build a class rather than an instance,
# we have to instantiate an almostfunc and *then* call it.
class AlmostFunction(type):
    def __new__(cls, name, bases, dct):
        print("In %s.__new__(%s, %s, {...})" % (cls.__name__,name,bases))
        return super().__new__(cls, name, bases, dct)

class almostfunc(metaclass = AlmostFunction):
    def __call__(self, *args, **kwargs):
        print("In almostfunc.__call__%s" % (str(args)))

almostfunc()()
print()

# With one minor change, we can make a Function metaclass that
# actually works as expected. Just return an instance in the metaclass
class Function(type):
    def __new__(cls, name, bases, dct):
        print("In %s.__new__(%s, %s, {...})" % (cls.__name__,name,bases))
        return super().__new__(cls, name, bases, dct)()

class func(metaclass = Function):
    def __call__(self, *args, **kwargs):
        print("In %s.__call__%s" % (type(self).__name__, str(args)))
func()
print()

# This is weird.
class FunctionWeird(type):
    def __new__(cls, name, bases, dct):
        print("In %s.__new__(%s, %s, {...})" % (cls.__name__,name,bases))
        #return super().__new__(cls, name, bases, dct).self
        return dct['self']

class funcweird(metaclass = FunctionWeird):
    print("In %s class body" % (__qualname__))
    def self(a=1, b=2, c=3):
        print("In %s" % funcweird.__qualname__)

funcweird()
print()

# This is just playing around with metaclasses
class Meta(type):
    def __new__(cls, name, bases, dct):
        print("In %s.__new__(%s, %s, {...})" % (cls.__name__,name,bases))
        neo = {}
        for key in dct:
            val = dct[key]
            if isinstance(val, str) and ('J' in val):
                neo[key] = 'Yo mama'
            elif key == 'sex':
                neo['sexual preference'] = 'fe' + dct[key]
            else:
                neo[key] = dct[key]
        return type(name, bases, neo)

class Thing(metaclass = Meta):
    name = "Jason"
    sex  = "male"
    age  = 28

visible_items = filter(lambda p: p[0][0] != '_', Thing.__dict__.items())
for thing in visible_items:
    print(thing)


