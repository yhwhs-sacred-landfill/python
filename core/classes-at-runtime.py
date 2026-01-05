#!/usr/bin/python3

# A factory that continuously generates classes from dicts at runtime

def class_factory(dct = dict(x=666, y=69)):
    n = 0
    while True:
        yield type("Class%s" % n, (), dct)
        n += 1
        dct["key"+str(n)] = "value"+str(n)

cf = class_factory()
for i in range(5):
    c = next(cf)
    print(c.__name__)
    [print(x) for x in sorted(c.__dict__.items()) if x[0][0] != '_']
    print()

