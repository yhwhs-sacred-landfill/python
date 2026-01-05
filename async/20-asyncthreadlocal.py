#!/usr/bin/env python3

import time
import asyncio
import threading

class Thread(threading.Thread):

    def log(self, prefix):
        msg = (f"{prefix} async_run: thread is "
               f"{threading.current_thread().name}, "
               f"loop is {self.local.loop} "
               f"at {id(self.local.loop)}"
        )
        print(msg)

    async def async_run(self, n):
        self.log(f"+++ {n}")
        await asyncio.sleep(1)
        self.log(f"--- {n}")

    def run(self, n=3, sequential=False):
        print(f"run: thread is {threading.current_thread()}")
        self.local = threading.local()
        self.local.loop = asyncio.new_event_loop()
        asyncio.set_event_loop(self.local.loop)
        if sequential:
            for k in range(n):
                self.local.loop.run_until_complete(self.async_run(k))
        else:
            coros = [self.async_run(k) for k in range(n)]
            coro  = asyncio.gather(*coros)
            self.local.loop.run_until_complete(coro)

start = time.time()
ts = [Thread() for n in range(3)]
[t.start() for t in ts]
[t.join() for t in ts]
end = time.time()
duration = end - start
print(f"took {duration:.2f}s")
