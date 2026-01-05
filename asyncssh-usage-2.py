#!/usr/bin/env python3

"""
    ssh and asyncio: a match made in heaven
"""

import os
import sys
import asyncio
import asyncssh
import itertools

class dataserver:
    user = 'trader'
    ip = '35.227.154.234'

class SSH:

    async def __new__(cls, ip, user=None):
        self = super().__new__(cls)
        self._ssh = await asyncssh.connect(ip, username=user)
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


async def main():
    ip, user = dataserver.ip, dataserver.user
    ssh = await asyncssh.connect(ip, username=user, client_username='jason')
    return ssh
    tickers = ['SPY', 'QQQ', 'TLT']
    resolutions = ['daily']
    adjustments = ['unadjusted']
    path = '/home/trader/Desktop/alpha/bin'
    cmds = [
        f"{path}/alphadata --tickers {t} --resolution {r} --adjustment {a}"
        for (t, r, a) in itertools.product(tickers, resolutions, adjustments)
    ]
    print(cmds)
    coros = [ssh.run(cmd) for cmd in cmds]
    tasks = [asyncio.create_task(coro) for coro in coros]
    for task in asyncio.as_completed(tasks):
        result = await task
        print(result.stdout.strip())
        print(result.stderr.strip())
    #results = asyncio.gather(*tasks)
    #print(results)


if __name__ == '__main__':
    loop = asyncio.get_event_loop()
    loop.run_until_complete(main())

