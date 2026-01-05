#!/usr/bin/python3

# We can even use property() outside of classes,
# though I'm not yet sure why we'd ever want to.
_cake = 99
p = property()
@p.getter
def p(): return _cake
@p.setter
def p(value): global _cake; _cake = value
@p.deleter
def p(): del _cake

print(p.fget())
p.fset(69)
print(p.fget())
