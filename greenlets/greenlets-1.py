from greenlet import greenlet

def foo():
    print(f"1. in foo before bar.switch()")
    gbar.switch()
    print(f"3. in foo after bar.switch()")
    return "foo done"

def bar():
    print(f"2. in bar before foo.switch()")
    gfoo.switch()
    print(f"4. in bar after foo.switch()")

gfoo = greenlet(foo)
gbar = greenlet(bar)
gfoo.switch()
