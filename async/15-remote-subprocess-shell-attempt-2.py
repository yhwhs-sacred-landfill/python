#!/usr/bin/env python3

"""
    ssh and asyncio: a match made in heaven
"""

import sys
import asyncio
import asyncssh

class SSH:

    async def __new__(cls, hostname):
        self = super().__new__(cls)
        self.hostname = hostname
        self._ssh = await asyncssh.connect(hostname)
        return self

    async def close(self):
        self._ssh.close()
        return await self._ssh.wait_closed()

    async def __aenter__(self):
        return self

    async def __aexit__(self, *exc_info):
        await self.close()

    async def run(self, cmd):
        result = await self._ssh.run(cmd, check=True)
        return result


async def SSH(hostname):
    return await asyncssh.connect(hostname)


async def main(hostname):
    ssh = await SSH(hostname)
    cmds = ['sleep 5 && hostname' for n in range(10)]
    coros = [ssh.run(cmd) for cmd in cmds]
    tasks = [asyncio.create_task(coro) for coro in coros]
    for task in asyncio.as_completed(tasks):
        result = await task
        print(result.stdout.strip())
    #results = asyncio.gather(*tasks)
    #print(results)

loop = asyncio.get_event_loop()
loop.run_until_complete(main('jaynes'))

