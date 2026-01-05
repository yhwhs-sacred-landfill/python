#!/usr/bin/env python3

import os
import sys
import asyncio

async def shell(cmd):
    proc = await asyncio.create_subprocess_shell(
        cmd,
        stdout=asyncio.subprocess.PIPE,
    )
    stdout, stderr = await proc.communicate()
    stdout = stdout.decode()
    return stdout


async def cowsay(msg):
    print(await shell(f"cowsay {msg!r}"))


async def main():
    await cowsay("Hello, world.")


if __name__ == '__main__':
    loop = asyncio.get_event_loop()
    result = loop.run_until_complete(main())
