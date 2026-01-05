#!/usr/bin/python3

# yield from <iterator>
# Shortens the invokation of things like:
# for x in iterator:
#   yield x
# and also does proper error handling,
# using .throw(), .send(), and .close()


print("FIRST EXAMPLE")
# FIRST EXAMPLE
def yieldfrom():
    g = __import__("itertools").count()
    yield from g

g = yieldfrom()
for i in range(10): print(next(g))
else: print()

print("SECOND EXAMPLE")
# SECOND EXAMPLE (SHOWS HOW ERRORS WORK WITH "YIELD FROM" STATEMENTS)
def gen(i = 0):
    while True:
        if i == 7:
            raise ValueError("Seven is too gay")
        else: 
            yield i
        i += 1

def yieldfrom():
    g = gen()
    try:
        yield from g
    except ValueError:
        print("Manually patching fuckup")
        yield 7
        yield from gen(i = 8)

g = yieldfrom()
for i in range(10):
    print(next(g))
