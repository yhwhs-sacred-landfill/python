#!/usr/bin/env python3

import time
from threading import Thread

def countdown(n):
    while n > 0:
        n -= 1

N = 100_000_000

begin = time.time()
countdown(N)
end = time.time()
print(f"Sequential version took {end - begin}")

begin = time.time()
threads = [Thread(target = countdown, args = (N//2,)) for _ in range(2)]
[thread.start() for thread in threads]
[thread.join() for thread in threads]
end = time.time()
print(f"2 threaded version took {end - begin}")

begin = time.time()
threads = [Thread(target = countdown, args = (N//4,)) for _ in range(4)]
[thread.start() for thread in threads]
[thread.join() for thread in threads]
end = time.time()
print(f"4 threaded version took {end - begin}")

begin = time.time()
threads = [Thread(target = countdown, args = (N//8,)) for _ in range(8)]
[thread.start() for thread in threads]
[thread.join() for thread in threads]
end = time.time()
print(f"8 threaded version took {end - begin}")

begin = time.time()
threads = [Thread(target = countdown, args = (N//16,)) for _ in range(16)]
[thread.start() for thread in threads]
[thread.join() for thread in threads]
end = time.time()
print(f"16 threaded version took {end - begin}")

begin = time.time()
threads = [Thread(target = countdown, args = (N//32,)) for _ in range(32)]
[thread.start() for thread in threads]
[thread.join() for thread in threads]
end = time.time()
print(f"32 threaded version took {end - begin}")

begin = time.time()
threads = [Thread(target = countdown, args = (N//64,)) for _ in range(64)]
[thread.start() for thread in threads]
[thread.join() for thread in threads]
end = time.time()
print(f"64 threaded version took {end - begin}")

