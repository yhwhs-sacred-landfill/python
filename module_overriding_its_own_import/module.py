import sys

def funky(x):
    print('Sup bitches?')
    return x**2

sys.modules['module'] = funky
