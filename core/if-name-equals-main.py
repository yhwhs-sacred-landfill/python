#!/usr/bin/env python2

def fib(n):    # write Fibonacci series up to n
    a, b = 0, 1
    while b < n:
        print b,
        a, b = b, a+b

def fib2(n): # return Fibonacci series up to n
    result = []
    a, b = 0, 1
    while b < n:
        result.append(b)
        a, b = b, a+b
    return result

# This isn't required, but it helps.
# When you run a module from the command line, by typing
# $ python fibo.py <arguments>
# the code in the module is run just as if you had imported it,
# but with __name__ set to "__main__", 
# since you're only running the module, not a script that calls it.
# So typing the following stuff lets us make the file usable as a script
# as well as an importable module, because the code that parses 
# the command line only runs if the module is run as the main file.
if __name__ == "__main__":
	import sys
	fib(int(sys.argv[1]))
