from greenlet import greenlet

def foo(n):
    print(f"1. in foo before bar.switch()", n)
    n = gbar.switch(n-1)
    print(f"3. in foo after bar.switch()", n)
    n = gbar.switch(n-1)
    return 69

def bar(n):
    print(f"2. in bar before foo.switch()", n)
    n = gfoo.switch(n-1)
    print(f"4. in bar after foo.switch()", n)
    n = gfoo.switch(n-1)
    return 42

gfoo = greenlet(foo)
gbar = greenlet(bar)
x = gfoo.switch(10)
print(x)
