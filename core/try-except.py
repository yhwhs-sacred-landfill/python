#!/usr/bin/python2

#########################################################

# We can use try/except to make wrappers for functions

# This wrapper function tries to evaluate abs(x).
# If it fails, it politely tells the user.

def abs_wrapper(x):
    try:
        ans = abs(x)
    except:
        ans = "Nigga be careful!"
    return ans

#########################################################

try:
    x = 1/0
except ZeroDivisionError as err:
    print("Yo biatch. You did {0}".format(err))

#########################################################

while True:
    try:
        x = int( raw_input( "Please enter a number: " ) )
        break
    except ValueError:
        print "Oops! That was not a valid number. Try again."
    except (RuntimeError, TypeError, NameError):
        pass

#########################################################

import sys

try:
    f = open('myfile.txt')
    s = f.readline()
    i = int(s.strip())
except IOError as err:
    print "I/O error: {0}".format(err)
except ValueError:
    print "Could not convert data to an integer."
except:
    print "Unexpected error:", sys.exc_info()[0]
    raise

#########################################################

import sys

for arg in sys.argv[1:]:
    try:
        f = open(arg, 'r')
    except IOError:
        print('cannot open', arg)
    else:
        print(arg, 'has', len(f.readlines()), 'lines')
        f.close()

#########################################################

try:
    num = float(raw_input("Enter your name: ")) #This is really a string
except(ValueError):
    print "Oops! Something fucked up."
except(IOError):
    print "Oops! You got an I/O Error."
else: 
    print "You entered a valid number:", num

#########################################################
