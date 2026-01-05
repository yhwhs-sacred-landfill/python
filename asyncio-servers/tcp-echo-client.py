#!/usr/bin/env python3

import sys
import asyncio

class EchoClientProtocol(asyncio.Protocol):
    def __init__(self, message, done_future):
        self.message = message
        self.done_future = done_future

    def connection_made(self, transport):
        transport.write(self.message.encode())
        print(f"Data sent: {self.message!r}")

    def data_received(self, data):
        print(f"Data received: {data.decode()!r}")

    def connection_lost(self, exc):
        print(f"The server closed the connection")
        self.done_future.set_result(True)


async def main(message='Hello World!', host='127.0.0.1', port=8888):

    loop = asyncio.get_running_loop()

    done_future = loop.create_future()

    transport, protocol = await loop.create_connection(
        lambda: EchoClientProtocol(message, done_future),
        host,
        port,
    )

    # Wait until the protocol signals that the connection
    # is lost and close the transport.
    try:
        await done_future
    finally:
        transport.close()


if __name__ == '__main__':
    loop = asyncio.new_event_loop()
    loop.run_until_complete(main())
    loop.close()

