#!/usr/bin/env python3

def blank():
    pass

c = 69
def body(a):
    b = 22
    return (a**2, b, c)

def typed(a:float) -> float:
    pass

# change the function's code
blank.__code__ = body.__code__

# change the function's name
new_name = 'myfunc'
blank.__code__ = blank.__code__.replace(co_name=new_name)
blank.__namename__ = new_name
blank.__qualname__ = new_name

# change the function's varnames
blank(a=3)
blank.__code__ = blank.__code__.replace(co_varnames=('x',))
blank(x=3)

# change the power inside the function
blank.__code__ = blank.__code__.replace(co_consts=(None, 22, 3))
assert blank(x=2) == (8, 22, 69)

# change the local variable inside the function
blank.__code__ = blank.__code__.replace(co_consts=(None, 42, 3))
assert blank(0) == (0, 42, 69)

# change the bytecode of the function
# to swap the order in which the tuple is built
def patch_bytecode(body):
    old_bytes = list(body.__code__.co_code)
    new_bytes = old_bytes[:-8] + old_bytes[-6:-4] + old_bytes[-8:-6] + old_bytes[-4:]
    new_bytecode = bytes(new_bytes)
    return new_bytecode

new_bytecode = patch_bytecode(body)
blank.__code__ = blank.__code__.replace(co_code=new_bytecode)
assert blank(0) == (0, 69, 42)

