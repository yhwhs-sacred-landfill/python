#!/usr/bin/env python3

import sys
import time
import random

class Harder(Exception): pass
class Softer(Exception): pass
class Confusion(Exception): pass

def gen():
    o = 0
    n = 1
    w = 0.15
    dw = 0.05
    minw = 0.01
    maxw = 2.00
    prev = None
    while True:
        i = None
        e = None
        n += 1
        streak = 1
        if n >= 1_000_000:
            print("Bitch is you tryna kill me?", file=sys.stderr)
            sys.exit(69)
        try:
            i = yield o
        except Harder as exc:
            e = exc
            o2 = o*(1 + w*random.random())
        except Softer as exc:
            e = exc
            o2 = o*(1 - w*random.random())
        else:
            o2 = o + 1
        finally:
            if e is None:
                o = o + 1
            else:
                print(f"Generator received exception: {e!r}")

                if type(e) == Softer:
                    o = max([o-1, o2])
                elif type(e) == Harder:
                    o = max([o+1, o2])
                else:
                    raise Confusion

                if type(e) == type(prev):
                    w *= 1 + streak*dw
                    streak += 1
                else:
                    streak = 1
                    w *= 1 - streak*dw

            w = max([minw, w])
            w = min([maxw, w])
            o = round(o)
            print(f"n is {n}")

def maybe_change_preferences(perfect):
    perfect2 = perfect
    if random.random() < 0.0001:
        perfect2 = perfect*1.001
    elif random.random() > 0.9999:
        perfect2 = perfect*0.999

    perfect2 = round(perfect2)
    if perfect != perfect2:
        print(f"Nonstationarity: {perfect} -> {perfect2}")
        perfect = perfect2
        nonstationarities.append(perfect2)
    return perfect2

g = gen()

i = None
o = g.send(i)
perfect = random.randint(10, 10_000_000)
nonstationarities = []

perfect = maybe_change_preferences(perfect)

while True:
    print(o)
    if o < perfect:
        o = g.throw(Harder)
    elif o == perfect:
        print(f"Ahh, just right: {perfect}")
        break
    elif o > perfect:
        o = g.throw(Softer)
    else:
        raise Confusion("Wtf?")

    perfect = maybe_change_preferences(perfect)

print(f"nonstationarities: {nonstationarities}")
