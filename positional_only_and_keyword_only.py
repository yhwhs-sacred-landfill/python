#!/usr/bin/env python3

def a(x, y=42):
    return (x, y)

def b(x, *, y=42):
    return (x, y)

def c(x, /, y=42):
    return (x, y)

def d(x, /, *, y=42):
    return (x, y)


for f in (a,b,c,d):

    print('='*20)

    fname = f.__name__

    code = f'{fname}(1,2)'
    try:
        print('yes:', code, eval(code))
    except Exception as e:
        print('no:', code, e)

    code = f'{fname}(x=1,2)'
    try:
        print('yes:', code, eval(code))
    except Exception as e:
        print('no:', code, e)

    code = f'{fname}(1,y=2)'
    try:
        print('yes:', code, eval(code))
    except Exception as e:
        print('no:', code, e)

    code = f'{fname}(x=1,y=2)'
    try:
        print('yes:', code, eval(code))
    except Exception as e:
        print('no:', code, e)

else:

    print('='*20)

