#!/usr/bin/env python3

import asyncio

class EchoServerProtocol(asyncio.Protocol):

    def connection_made(self, transport):
        peername = transport.get_extra_info('peername')
        print(f"protocol.connection_made: connection from {peername}")
        self.transport = transport

    def data_received(self, data):
        message = data.decode()
        print(f"protocol.data_received: data received: {message!r}")

        print(f"protocol.data_received: send: {message!r}")
        self.transport.write(data)

        print(f"protocol.data_received: closing the client socket")
        self.transport.close()


async def main(host='127.0.0.1', port=8888):

    loop = asyncio.get_running_loop()

    server = await loop.create_server(
        lambda: EchoServerProtocol(),
        host,
        port,
    )

    async with server:
        await server.serve_forever()


if __name__ == '__main__':
    loop = asyncio.new_event_loop()
    loop.run_until_complete(main())
    loop.close()
