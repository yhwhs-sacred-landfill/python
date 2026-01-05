#!/usr/bin/env python3

def example1():
    d1 = {'a': 42, 'b': 69}
    d2 = {'b': 42, 'c': 69}
    d3 = {}
    d4 = 42
    d5 = [{'a':100}, {'a': 79}]

    for d in (d1, d2, d3, d4, d5):
        match d:
            case {'a': x, 'b': y}:
                print(f"It's a dict with keys 'a' and 'b'", d)
            case {'a': x}:
                print(f"It's a dict with key 'a', and 'a's value is {x}")
            case [*ds] if all(type(t) is dict for t in ds):
                print(f"It's that thing")
            case {} if len(d) == 0:
                print(f"It's an empty dict")
            case {}:
                print(f"It's a dict without key 'a', and it looks like:", d)
            case _:
                print(f"Who knows bro, it's just this:", d)

def take(n, a):
    match (n, a):
        case (0, _):
            return []
        case (_, []):
            return []
        case (n, a):
            return [a[0]] + take(n-1, a[1:])

def backwards(a):
    match a:
        case [x]:
            return a
        case (x, *xs):
            print('path 1')
            print(type(xs))
            return backwards(xs) + [x]
        case [x, *xs]:
            print('path 2')
            print(type(xs))
            return backwards(xs) + [x]
        case str(a):
            return a[::-1]

class dog:
    __match_args__ = ('name', 'temperature')
    def __init__(self, name='hudson', temperature='hot'):
        self.name = name
        self.temperature = temperature
    def __repr__(self):
        return f"{self.name}-the-hotdog"

def dog_catcher(a):
    match a:
        case dog('hudson' | 'jason', temp):
            return f"{a} is my dog, he's {temp} as fuck and he's {a.name}"
        #case dog(name) if name in {'hudson', 'jason'}:
        #    return f"{a} is my dog, I know this dog, he's {name}"
