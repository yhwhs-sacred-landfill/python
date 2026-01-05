#!/usr/bin/env python3

"""
    Distributed computing hello world.
"""

import os
import sys
import types
import logging
import asyncio
import argparse
import platform
import traceback
import subprocess

import dill as pickle

TASK_HEADER_LENGTH = 8
RESULT_HEADER_LENGTH = 8


def parse_command_line(args=None):

    parser = argparse.ArgumentParser()

    parser.add_argument(
        "mode",
        choices = ['server', 'client', 'both'],
        help = "Positional Arguments."
    )

    parser.add_argument(
        "-H",
        "--host",
        type = str,
        default = None,
        help = "Host or address on which to run client or server."
    )

    parser.add_argument(
        "-p",
        "--port",
        type = int,
        default = 8888,
        help = "Port on which to run application."
    )

    config = parser.parse_args(args)

    if config.host is None:
        if config.mode == 'server':
            config.host = get_local_ip()
        elif config.mode == 'client':
            raise ValueError("Need a host for client mode.")
        elif config.mode == 'both':
            config.host = '127.0.0.1'
        else:
            raise ValueError(f"Unrecognized mode: {mode}")
    elif config.host.lower() in NODES:
        config.host = NODES[config.host.lower()]

    return config


def get_logger(name, level=logging.DEBUG):

    class HostnameFilter(logging.Filter):
        hostname = platform.node()

        def filter(self, record):
            record.hostname = HostnameFilter.hostname
            return True

    format = '%(asctime)s %(hostname)s: %(message)s'
    formatter = logging.Formatter(format, datefmt='%b %d %H:%M:%S')
    handler = logging.StreamHandler()
    handler.addFilter(HostnameFilter())
    handler.setFormatter(formatter)

    logger = logging.getLogger(name)
    logger.addHandler(handler)
    logger.setLevel(level)
    return logger


def to_bytes(func):
    return pickle.dumps(func)


def from_bytes(data):
    return pickle.loads(data)


async def server_receive_task(reader):
    try:
        LOG.info(f'Server requesting header of length {TASK_HEADER_LENGTH}')
        task_len_bytes = await reader.read(TASK_HEADER_LENGTH)
        LOG.info(f'Server received header of length {len(task_len_bytes)}')
        task_len = int.from_bytes(task_len_bytes, 'little')
        LOG.info(f'Server requesting body of length {task_len}')
        task_bytes = await reader.read(task_len)
        LOG.info(f'Server received body of length {len(task_bytes)}')
        task = await task_bytes_to_task(task_bytes)
        LOG.info(f'Received: {task}')
        return task
    except BaseException as exc:
        exc_type, exc_value, tb = sys.exc_info()
        traceback.print_tb(tb)
        LOG.info(f"server_receive_task raised: {type(exc)} {exc}")
        return exc



async def task_bytes_to_task(task_bytes):
    func = from_bytes(task_bytes)
    return func


async def server_run_task(task):
    code = task['code']
    args = task['args']
    kwds = task['kwds']
    namespaces = task['namespaces']
    #for k, v in namespaces['globals'].items():
    #    globals()[k] = v
    FUNCTION.__code__ = code

    try:
        result = FUNCTION(*args, **kwds)
    except BaseException as exc:
        exc_type, exc_value, tb = sys.exc_info()
        traceback.print_tb(tb)
        LOG.info(f"server_run_task raised: {type(exc)} {exc}")
        result = exc
    return result


async def server_send_result(writer, result):
    result_bytes = to_bytes(result)
    result_bytes_len = len(result_bytes)
    header = result_bytes_len.to_bytes(RESULT_HEADER_LENGTH, 'little')
    message = header + result_bytes
    written = writer.write(message)
    try:
        await writer.drain()
        return None
    except BaseException as exc:
        exc_type, exc_value, tb = sys.exc_info()
        traceback.print_tb(tb)
        LOG.info(f"server_send_result: writer.drain() raised: {type(exc)} {exc}")
        return exc


async def server_connection_handler(reader, writer):
    while True:
        task = await server_receive_task(reader)
        if isinstance(task, BaseException):
            LOG.info(task)
            break
        result = await server_run_task(task)
        final = await server_send_result(writer, result)
        if isinstance(final, BaseException):
            break
    LOG.info(f"Connection closed.")


async def server_main(host, port):
    server = await asyncio.start_server(server_connection_handler, host, port)
    async with server:
        await server.serve_forever()


async def client_open_connection(host, port):
    max_attempts = 32
    sleep_time = 0.01
    for attempt in range(max_attempts):
        try:
            reader, writer = await asyncio.open_connection(host, port)
            return reader, writer
        except:
            await asyncio.sleep(sleep_time)
            sleep_time = max([1.0, 2*sleep_time])
    raise ConnectionError(f"client could not connect to server.")


async def function_to_bytes(func, *args, **kwds):
    code = func.__code__
    module = func.__module__
    from functions import get_namespaces
    namespaces = get_namespaces(func)
    task = {
        'code': code,
        'args': args,
        'kwds': kwds,
        'namespaces': namespaces,
    }
    task_bytes = to_bytes(task)
    task_bytes_len = len(task_bytes).to_bytes(TASK_HEADER_LENGTH, 'little')
    message = task_bytes_len + task_bytes
    return message


async def result_bytes_to_result(result_bytes):
    result = from_bytes(result_bytes)
    return result


async def client_main(host, port):

    reader, writer = await client_open_connection(host, port)
    from remotely import foo, bar
    for func in (foo,):
        task_bytes = await function_to_bytes(func)
        LOG.info(f'Client sending: {len(task_bytes)} bytes')
        writer.write(task_bytes)
        await writer.drain()
        LOG.info(f'Client requesting header of length {RESULT_HEADER_LENGTH}')
        result_len_bytes = await reader.read(RESULT_HEADER_LENGTH)
        LOG.info(f'Client received header of length {len(result_len_bytes)}')
        result_len = int.from_bytes(result_len_bytes, 'little')
        LOG.info(f'Client requesting body of length {result_len}')
        result_bytes = await reader.read(result_len)
        LOG.info(f'Client received body of length {len(result_bytes)}')
        result = await result_bytes_to_result(result_bytes)
        LOG.info(f'Received: {result}')
        LOG.info('Closing the connection')
        writer.close()
        await writer.wait_closed()


def get_local_ip():
    cmd = """ip addr | grep 'inet ' | sed -r 's@^[ ]+@@g' | cut -f2 -d' ' | cut -f1 -d/"""
    ips = os.popen(cmd).read().splitlines()
    return [ip for ip in ips if ip != '127.0.0.1'][0]


def main(mode, host, port):
    loop = asyncio.get_event_loop()
    if mode == 'client':
        tasks = [client_main(host, port)]
    elif mode == 'server':
        tasks = [server_main(host, port)]
    elif mode == 'both':
        tasks = [client_main(host, port), server_main(host, port)]
    else:
        raise ValueError(mode)
    loop.run_until_complete(asyncio.gather(*tasks))

NODES = {
    'jaynes': '192.168.4.38',
    'shannon': '192.168.4.47',
}

LOG = get_logger(__name__, level=logging.DEBUG)


def FUNCTION(*args, **kwds):
    """ Dummy function object used to execute remote code objects. """
    pass


if __name__ == '__main__':
    config = parse_command_line(sys.argv[1:])
    mode = config.mode
    host = config.host
    port = config.port
    LOG.info(f"mode is {mode}")
    LOG.info(f"host is {host}")
    LOG.info(f"port is {port}")
    sys.exit(main(mode, host, port))

