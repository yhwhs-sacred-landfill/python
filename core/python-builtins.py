# BUILT-IN FUNCTIONS
# Notes on http://docs.python.org/2/library/functions.html

# abs: The absolute value function
abs(x)

# all: True iff all elements of the "iterable" are true
all(iterable)

# any: True iff some element of the "iterable" is true
any(iterable)

# bin: Convert an integer to a binary string
bin(x)

# bool: Convert a (possibly empty) value to a boolean.
bool([x])

# callable: Return True if object appears callable. e.g., callable(abs) == True
callable(object)

# chr: Return the ASCII string for an integer. Opposite of ord
chr(x)

# cmp: Compare two objects. Gives -1 if x < y, 0 if x == y, 1 if x > y.
cmp(x,y)

# complex: Create a complex number from two real numbers, or from a string.
complex(x,y)

# delattr: Deletes the named attribute, if the object allows it. 
# Note: delattr(x, 'foo') is the same as del x.foo
delattr(object,name)

# dict: Create a new dictionary. See dictionary documentation for more
dict(**kwarg)
dict(mapping, **kwarg)
dict(iterable, **kwarg)

# dir: Without arguments, dir returns the list of names in current local scope.
# With an argument, it tries to return a list of the object's attributes.
dir([object])

# divmod: Returns quotient and remainder. e.g., divmod(10,7) returns (1,3)
divmod(a,b)

# enumerate: Return an enumerate object. See also iter.
# e.g., x = enumerate([7,9,5,6],start=0), x.next(), x.next(), etc.
# e.g., y = enumerate(['Mon','Tue','Wed','Thu'],start=1), y.next(), etc.
# e.g., z = ['Spring', 'Summer', 'Fall', 'Winter']; list(enumerate(z))
enumerate(sequence, start = 0)

# eval: Execute strings as if they were code. 
# e.g., x = 1; print eval('x+1'); will print 2. 
eval(expression[, globals[, locals]])

# execfile: Similar to the exec statement, but takes a file instead of a string.
# Different from the import statement b/c it doesn't use module administration.
# It simply reads the file literally and does not create a new module.
# e.g., execfile('hello') will execute any python code in the file named hello.
execfile(filename[, globals[, locals]])

# file: Constructor for the file type. When opening a file, it is better to use open() instead of invoking this constructor directly.
file(name[, mode[, buffering]])

# filter: Returns the subset of the iterable for which function returns True.
# e.g., filter(abs,[1,0,2,0,3,0]) returns [1,2,3]
# Equivalent to [item for item in iterable if function(item)]
filter(function, iterable)

# float: Convert a string or number to floating point. Also works with nan & inf
float([x])

# format: Convert a value to a standardized, "formatted" representation.
# e.g., format(3) == '3', format(3.00000) == '3.0'
# Apparently, there is a whole "format specification mini-language."
format(value[, format_spec])

# frozenset: Return a new frozenset object [taking elements from iterable]
# Frozenset is a container, like list, tuple, set, and dict.
frozenset([iterable])

# getattr: Return the value of the named attribute of object.
# getattr(x, 'foo') is equivalent to x.foo
getattr(object, name[, default])

# globals(): Return a dictionary representing the current global symbol table.
globals()

# hasattr: True if name is of one of the object’s attributes, False if not.
# e.g., hasattr(type,'boop') is False, but hasattr(type,'__doc__') is True.
# and we can then execute print type.__doc__ to see the documentation.
hasattr(object, name)

# hash: Return the hash value of an object (if it has one). They are used to quickly compare dictionary keys during a dictionary lookup. Numeric values that compare equal have the same hash value (even if they are of different types, as is the case for 1 and 1.0).
hash(object)

# help: Invoke the built-in help system
help([object])

# hex: Convert an integer of any size to a hex string.
# To do the same for floats, use float.hex()
hex(x)

# id: Return the "identity" of an object. This is an integer which is guaranteed to be unique and constant for this object during its lifetime.
id(object)

# input: Input code. Equivalent to eval(raw_input(prompt))
# name = input("Type your name: ") will give an error if it receives Jason.
# It will return successfully if it receives "Jason" (i.e., quotes required)
input([prompt])

# int: Convert a number or string to an integer.
int(x=0)
int(x, base=10)

# isinstance: Return true if the object is an instance of classinfo, or of a (direct, indirect or virtual) subclass thereof. e.g., isinstance(3,int) == True
isinstance(object, classinfo)

# issubclass: Return true if class is a subclass (direct, indirect or virtual) of classinfo.
issubclass(class, classinfo)

# iter: Returns an iterator object. See also enumerate.
# e.g., x = iter([7,9,5,6]), x.next(), x.next(), etc.
# e.g., y = iter(['Mon','Tue','Wed','Thu']), y.next(), etc.
# Its fancy usage notation is iter(o[, sentinel]). For now, this should suffice:
iter(iterable)

# len: Return the length of an object
# Argument may be a sequence (string, tuple, list) or a mapping (dictionary)
len(s)

# list: Return a list whose items are the same and in the same order as iterable‘s items. iterable may be either a sequence, a container that supports iteration, or an iterator object. 
# If iterable is already a list, a copy is returned, similar to iterable[:]
# For instance, list('abc') returns ['a', 'b', 'c'] and list( (1, 2, 3) ) returns [1, 2, 3]. If no argument is given, returns a new empty list, [].
list([iterable])

# locals: Update and return a dictionary of the current local symbol table.
locals()

# long: Convert a string or number to a long integer.
long(x=0)
long(x, base=10)

# map: Apply function to every item of iterable and return list of results
# Similar to Haskell's map.
# >>> map(type, ['s', 3, abs]) will return:
# [<type 'str'>, <type 'int'>, <type 'builtin_function_or_method'>]
map(function, iterable, ...)

# max: Return the largest item in an iterable or the largest of two or more arguments.
max(iterable[, key])
max(arg1, arg2, *args[, key])

# memoryview: Return a "memory view" object made from the given argument. e.g.,
# >>> memoryview('3')
# <memory at 0x7ff8a09d82b0>
memoryview(obj)

# min: The opposite of max
min(iterable[, key])
min(arg1, arg2, *args[, key])

# next: Retrieve the next item from the iterator by calling its next() method. If default is given, it is returned if the iterator is exhausted, otherwise StopIteration is raised.
next(iterator[, default])

# object: Return a new featureless object. object is a base for all new style classes. It has the methods that are common to all instances of new style classes.
object()

# oct: Convert an integer to an octal string
oct(x)

# open: Open a file, returning an object of the file type described in section File Objects. If the file cannot be opened, IOError is raised.
# Common modes: r (read), w (write), a (append), [r|w|a]b (binary mode)
# Modes 'r+' 'w+' and 'a+' open the file for updating ('w+' truncates the file) 
# More modes: 'U' and 'rU' open the file with "Universal newlines support"
# Newline dialects: \n on Unix, \r on Macintosh, \r\n on Windows 
open(name[, mode[, buffering]])

# ord: Unicode stuff. Given a string of length one, return an integer representing the Unicode code point of the character when the argument is a unicode object, or the value of the byte when the argument is an 8-bit string. For example, ord('a') returns the integer 97, ord(u'\u2020') returns 8224. This is the inverse of chr() for 8-bit strings and of unichr() for unicode objects.
ord(c)

# pow: Return x to the power y; if z is present, return x to the power y, modulo z (computed more efficiently than pow(x, y) % z). The two-argument form pow(x, y) is equivalent to using the power operator: x**y.
pow(x, y[, z])

# print: Print objects to the stream file, separated by sep and followed by end. sep, end and file, if present, must be given as keyword arguments.
# e.g., print("Cake\nCake\nCake\nCake", sep=' ', end='\n', file=sys.stdout)
# Note: This is the print function from python 3. To use it in python 2, type:
# from __future__ import print_function
print(*objects, sep=' ', end='\n', file=sys.stdout)

# [!!!] property: Return a property attribute for new-style classes (classes that derive from object). fget is a function for getting an attribute value, likewise fset is a function for setting, and fdel a function for del'ing, an attribute. Typical use is to define a managed attribute x:
# If c is an instance of the class C, then 
# c.x will invoke the getter, 
# c.x = value will invoke the setter and 
# del c.x will invoke the deleter.
property([fget[, fset[, fdel[, doc]]]])

# range: A versatile function to create lists containing arithmetic progressions. It is most often used in for loops.
range(stop)
range(start, stop[, step])

# raw_input: If the prompt argument is present, it is written to standard output without a trailing newline. The function then reads a line from input, converts it to a string (stripping a trailing newline), and returns that.
# If the readline module was loaded, then raw_input() will use it to provide elaborate line editing and history features.
raw_input([prompt])

# reduce: Analogous to "folding" in Haskell.
# reduce(lambda x, y: x+y, [1, 2, 3, 4, 5]) calculates ((((1+2)+3)+4)+5)
# The left argument, x, is the accumulated value and the right argument, y, is the update value from the iterable. If the optional initializer is present, it is placed before the items of the iterable in the calculation, and serves as a default when the iterable is empty.
reduce(function, iterable[, initializer])

# reload: Reload a previously imported module. Analogous to :r in Haskell.
reload(module)

# repr: Return a string containing a printable representation of an object. This is the same value yielded by conversions. Examples:
# >>> repr(3)
# '3'
# >>> repr(abs)
# '<built-in function abs>'
# >>> repr(type)
# "<type 'type'>"
repr(object)

# reversed: Return a reverse iterator.
# >>> x = [1,5,7,4,6,4,3]
# >>> y = reversed(x)
# >>> y.next()
# 3
reversed(seq)

# round: Return the floating point value number rounded to ndigits digits after the decimal point. If ndigits is omitted, it defaults to zero.
# e.g., round(8.765432,2) == 8.77
round(number[, ndigits])

# set: Return a new set object, optionally with elements taken from iterable. set is a built-in class.
set([iterable])

# setattr: The counterpart of getattr()
# setattr(x, 'foobar', 123) is equivalent to x.foobar = 123.
setattr(object, name, value)

# slice: Return a slice object representing the set of indices specified by range(start, stop, step).
slice(stop)
slice(start, stop[, step])

# sorted: Return a new sorted list from the items in iterable.
sorted(iterable[, cmp[, key[, reverse]]])

# staticmethod: Return a static method for function.
staticmethod(function)

# str: Return a string containing a nicely printable representation of an object. For strings, this returns the string itself. The difference with repr(object) is that str(object) does not always attempt to return a string that is acceptable to eval(); its goal is to return a printable string. If no argument is given, returns the empty string, ''.
str(object='')

# sum: Sums start and the items of an iterable from left to right and returns the total. start defaults to 0. The iterable‘s items are normally numbers, and the start value is not allowed to be a string.
sum(iterable[, start])

# super: Return a proxy object that delegates method calls to a parent or sibling class of type. This is useful for accessing inherited methods that have been overridden in a class. The search order is same as that used by getattr() except that the type itself is skipped.
super(type[, object-or-type])

# tuple: Convert an (optional) iterable to the obvious corresponding tuple.
tuple([iterable])

# type: With one argument, return the type of an object. With three arguments, return a new type object. This is essentially a dynamic form of the class statement.
type(object)
type(name, bases, dict)

# unichr: Return the Unicode string of one character whose Unicode code is the integer i. 
# >>> unichr(3) returns u'\x03'
# >>> unichr(10) returns u'\n'
unichr(i)

# RESUME HERE !!!

# unicode: Return the Unicode string version of object. Gone in Pyton 3.
unicode(object='')
unicode(object[, encoding[, errors]])

# vars: Return the __dict__ attribute for a module, class, instance, or any other object with a __dict__ attribute.
vars([object])

# xrange: This function is very similar to range(), but returns an xrange object instead of a list. Gone in Python 3, I think.
xrange(stop)
xrange(start, stop[, step])

# zip: Similar to zip in Haskell. Takes n lists and returns one list of n-tuples, in the natural way. e.g., The "Jackson Five" object:
# >>> zip(['a','b','c'],[1,2,3])
# [('a', 1), ('b', 2), ('c', 3)]
zip([iterable, ...])


# Non-essential Built-in functions. Mostly for backwards compatibility.

# apply: The function argument must be a callable object (a user-defined or built-in function or method, or a class object) and the args argument must be a sequence.
# apply(lambda x,y: x+y, [4,5])
apply(function, args[, keywords])

# buffer: The object argument must be an object that supports the buffer call interface (such as strings, arrays, and buffers).
buffer(object[, offset[, size]])

# coerce: Return a tuple consisting of the two numeric arguments converted to a common type, using the same rules as used by arithmetic operations.
coerce(x, y)

# intern: Enter string in the table of "interned" strings and return the interned string – which is string itself or a copy.
intern(string)
























