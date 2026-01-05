#!/usr/bin/env python3

def coroutine(func):
    co = func.__code__
    func.__code__ = co.replace(co_flags = co.co_flags | 0x120)
    return func

@coroutine
def beep():
    print('Hello...')
    yield
    return 1

@coroutine
def boop():
    print('...World')
    return 2

def borp():
    return 3

bomp = coroutine(lambda: ((yield), 4)[1])

async def main():
    a = await beep()
    b = await boop()
    c = await coroutine(borp)()
    d = await bomp()
    return a+b+c+d

coro = main()
while True:
    try:
        print(f"Running coroutine.")
        coro.send(None)
    except StopIteration as exc:
        result = exc.value
        break

print(result)
