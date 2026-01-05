# BUILT-IN TYPES
# Notes on http://docs.python.org/2/library/stdtypes.html

# Note Historically (until release 2.2), Python’s built-in types have differed from user-defined types because it was not possible to use the built-in types as the basis for object-oriented inheritance. This limitation no longer exists.

# TRUTH VALUE TESTING
# False: Objects that evaluate to "False" when tested for a truth value.
# None
# False
# zero of any numeric type, for example, 0, 0L, 0.0, 0j.
# any empty sequence, for example, '', (), [].
# any empty mapping, for example, {}.
# instances of user-defined classes, if the class defines a __nonzero__() or __len__() method, when that method returns the integer zero or bool value False.

# BOOLEAN OPERATIONS
x or y      # Only evaluates second argument if the first is False.
x and y     # Only evaluates second argument if the first is True.
not x       # not a == b is interpreted as not (a == b). a == not b is an error.

# COMPARISONS
<	    # strictly less than	 
<=	    # less than or equal	 
>	    # strictly greater than	 
>=	    # greater than or equal	 
==	    # equal	 
!=	    # not equal	(1)
is	    # object identity	 
is not	# negated object identity

# NUMERIC TYPES
int
float
long
complex

# Operation     Result
x + y	        sum of x and y	 
x - y	        difference of x and y	 
x * y	        product of x and y	 
x / y	        quotient of x and y
x // y	        (floored) quotient of x and y
x % y	        remainder of x / y
-x	x           negated	 
+x	x           unchanged	 
abs(x)	        absolute value or magnitude of x
int(x)	        x converted to integer
long(x)	        x converted to long integer
float(x)        x converted to floating point
complex(re,im)	a complex number with real part re & imaginary part im.
c.conjugate()	conjugate of the complex number c. (Identity on reals)	 
divmod(x, y)	the pair (x // y, x % y)
pow(x, y)	    x to the power y
x ** y	        x to the power y

# BITWISE OPERATIONS ON INTEGER TYPES
# Bitwise operations only make sense for integers. 
# Negative numbers are treated as their 2's complement value

# Operation     Result
x | y	        bitwise or of x and y
x ^ y	        bitwise exclusive or of x and y
x & y	        bitwise and of x and y
x << n	        x shifted left by n bits
x >> n	        x shifted right by n bits
~x	            the bits of x inverted



















