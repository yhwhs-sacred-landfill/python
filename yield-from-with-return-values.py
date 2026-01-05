#!/usr/bin/python3

# How the return value of the 'yield from' expression works.
def subgenerator():
    for i in range(10):
        yield i**2
    return 'Hello there'

def generator():
    ret = yield from subgenerator()
    print(ret)
    return 42

for x in generator():
    print(x)

print("==============")

# If we want to get the 42, we have to use a
# more manual style of obtaining the generator's
# values, since the 42 ends up being the *value*
# of the StopIteration exception raised at the
# end of the generator.
g = generator()
while True:
    try:
        x = next(g)
        print(x)
    except StopIteration as e:
        print(e.value)
        break
