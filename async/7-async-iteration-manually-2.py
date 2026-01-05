#!/usr/bin/env python3

async def foo(x):
    print("In foo")
    x += 2
    y = yield x
    print(f"In foo after yield 1, x is {x}, y is {y}")
    x += 2
    y = yield x
    print(f"In foo after yield 2, x is {x}, y is {y}")
    return

agen = foo(4)
value = None
while True:
    try:
        agen.asend(value).send(value)
    except StopIteration as e:
        print(f'asend.send({value}) returned', e.value)
        value = e.value
    except StopAsyncIteration:
        print('Done')
        break

