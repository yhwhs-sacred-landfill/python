#!/usr/bin/env python3

import os
import sys
import asyncio


async def recv_msg(reader):
    try:
        return await reader.readline()
    except BrokenPipeError:
        print(f"Client disconnected during reader.readline()")
        return None


async def handle_msg(message):
    message = message.decode()
    response = f"Got: {message}"
    sys.stdout.write(response)
    return response.encode()


async def send_msg(writer, response):
    written = writer.write(response)
    try:
        await writer.drain()
        return None
    except Exception as exc:
        print(f"writer.drain() raised:", exc)
        return exc


async def connection_handler(reader, writer):
    while True:
        message = await recv_msg(reader)
        if not message: break
        response = await handle_msg(message)
        result = await send_msg(writer, response)
        if isinstance(result, Exception): break
    print(f"Connection closed.")


async def main(host, port):
    server = await asyncio.start_server(connection_handler, host, port)
    await server.serve_forever()

if __name__ == '__main__':
    host = '127.0.0.1'
    port = 8888
    loop = asyncio.get_event_loop()
    loop.run_until_complete(main(host, port))

