#!/usr/bin/env python3

import os
import sys
import asyncio
import subprocess

class remoteshell:

    async def __new__(cls, host):
        self = super().__new__(cls)
        self._processes = asyncio.Queue(maxsize=10)

        loop.create_task(self._stdout_reader())
        return self

    async def _new_connection_task(self):
        loop = asyncio.get_event_loop()
        coro = asyncio.create_subprocess_exec(
            'ssh',
            host,
            stdin=subprocess.PIPE,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
        )
        loop.create_task

    async def _stdout_reader(self):
        while True:
            line = await self.process.stdout.readline()
            await self._queue.put(line)

    async def run(self, cmd):
        cmd = cmd.rstrip('\n') + '\n'
        cmd_bytes = cmd.encode()
        self.process.stdin.write(cmd_bytes)
        await self.process.stdin.drain()
        output = await self._queue.get()
        return output.decode().rstrip('\n')


async def main():
    shell = await remoteshell(host='jaynes')
    print(await shell.run('hostname'))
    print(await shell.run('ls ~/Desktop'))
    print(await shell.run('hostname'))

#loop = asyncio.get_event_loop()
#loop.run_until_complete(main())
asyncio.run(main())

