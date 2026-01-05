#!/usr/bin/env python3

"""
    ssh and asyncio: a match made in heaven
"""

import sys
import asyncio
import asyncssh

async def ssh_run(hostname):
    # method 1: open and close ssh connection manually
    ssh = await asyncssh.connect(hostname)
    result = await ssh.run('ls ~/Desktop', check=True)
    print(result.stdout)
    result = await ssh.run('ls ~', check=True)
    print(result.stdout)
    ssh.close()
    await ssh.wait_closed()

    # method 2: open and close ssh connection manually
    async with await asyncssh.connect(hostname) as ssh:
        result = await ssh.run('hostname | cowsay', check=True)
        print(result.stdout)
        result = await ssh.run('cat /etc/hosts')
        print(result.stdout)

hostname = 'jaynes'
loop = asyncio.get_event_loop()
loop.run_until_complete(ssh_run(hostname))

