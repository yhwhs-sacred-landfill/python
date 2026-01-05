#!/usr/bin/python3

f = (lambda x: (exec(f'z=42', globals()), x**2 + z, exec('del z', globals()))[-2])

for n in range(10):
    print(f"f({n}) is {f(n)}")

assert f(3) == 51

try:
    z
except NameError:
    print(f"Hooray! z is undefined, as it should be.")
else:
    raise NameError("z should not be defined!")
finally:
    print(f"It worked, and all is well.")

