#!/usr/bin/python3

import asyncio

loop = asyncio.get_event_loop()

async def slow_operation(future):
    await asyncio.sleep(1)
    future.set_result('Future is done!')

def got_result(future):
    print(future.result())
    loop.stop()

future = asyncio.Future()
print("At step 1")
asyncio.ensure_future(slow_operation(future))
print("At step 2")
future.add_done_callback(got_result)
print("At step 3")
try:
    print("At step 4")
    loop.run_forever()
    print("At step 5")
finally:
    loop.close()
