#!/usr/bin/python3

import random

def G():
    while True:
        try:
            x = yield random.randrange(0, 100)
            if x == 42:
                raise StopIteration(f"Douglas Adams Exception.")
            if x is not None:
                print(f"Got x = {x}")
        except KeyError:
            print(f"Where are my keys?")
        except ValueError:
            print(f"Where are my values??")

def Jeez():
    a = yield from G(42)
    b = yield from G(69)
    print(a, b)
    return

gs = Jeez()
gs.send(None)

for n in range(100):
    x = gs.send(n)
    if x == 43:
        gs.send(KeyError)
    else:
        print(f"Top level got {x}.")
