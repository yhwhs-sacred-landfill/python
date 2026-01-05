#!/usr/bin/python3

import weakref

class Object:
    x = 69
    y = 666

o = Object()

# Using weakref.getweakrefcount (it is currently 0)
print(weakref.getweakrefcount(o))

# Using weakref.ref to create a weak reference
r = weakref.ref(o)
print(r() is o)
print(r().x is o.x and r().y is o.y)

# Using weakref.getweakrefcount again (it will now be 1)
print(weakref.getweakrefcount(o))

# Using weakref.proxy
print(weakref.proxy(o) == r())
print(weakref.proxy(o) is r())

# Using weakref.getweakrefcount again (it will now be 1)
print(weakref.getweakrefcount(o))

# Using weakref.getweakrefs
print(weakref.getweakrefs(o)[0] == r)
print(weakref.getweakrefs(o)[0] == weakref.proxy(o))
print(weakref.getweakrefs(o)[1] == r)
print(weakref.getweakrefs(o)[1] == weakref.proxy(o))

print(weakref.getweakrefs(o)[0] is r)
print(weakref.getweakrefs(o)[0] is weakref.proxy(o))
print(weakref.getweakrefs(o)[1] is r)
print(weakref.getweakrefs(o)[1] is weakref.proxy(o))

# Using weakref.WeakSet()
s = weakref.WeakSet()
s.add(o)
s.data
s.pop().x

