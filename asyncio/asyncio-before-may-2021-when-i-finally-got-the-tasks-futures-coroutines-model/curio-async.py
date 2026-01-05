#!/usr/bin/python3

import time
import curio

WAIT_SECS = 2

async def read_file(filename):
    print(f'Init reading {filename}')
    await curio.sleep(WAIT_SECS)
    fs = curio.io.FileStream(open(filename, 'rb'))
    result = await fs.read()
    print(f'Done reading {filename}')
    return result.decode()

async def _main():
    f1 = await read_file('/etc/hosts')
    f2 = await read_file('/etc/profile')
    f3 = await read_file('/etc/crontab')
    f4 = await read_file('/etc/wgetrc')
    return f1 + f2 + f3 + f4

async def main():
    f1 = await curio.spawn(read_file('/etc/hosts'))
    f2 = await curio.spawn(read_file('/etc/profile'))
    f3 = await curio.spawn(read_file('/etc/crontab'))
    f4 = await curio.spawn(read_file('/etc/wgetrc'))
    f5 = await curio.spawn(read_file('bigfile'))
    r5 = await f5.join()
    r4 = await f4.join()
    r3 = await f3.join()
    r2 = await f2.join()
    r1 = await f1.join()
    return [r1, r2, r3, r4, r5]

before = time.time()
result = curio.run(main)
after = time.time()
# print(result)
print(f'All io operations completed in a total of {after - before} seconds.')
