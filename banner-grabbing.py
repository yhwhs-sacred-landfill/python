#!/usr/bin/env python3

import re
import io
import socket
from contextlib import redirect_stdout, redirect_stderr
from concurrent.futures import ThreadPoolExecutor, as_completed

def resolve(host):
    if re.match('^\d(1, 3)[.]\d(1, 3)[.]\d(1, 3)[.]\d(1, 3)$', host):
        ip = host
    else:
        ip = socket.gethostbyname(host)
    return ip

def get_banner(host, port):
    ip = resolve(host)
    try:
        socket.setdefaulttimeout(2)
        s = socket.socket()
        s.connect((ip, port))
        banner = s.recv(1024)
        return banner
    except:
        return

def get_request(host, port):
    ip = resolve(host)
    try:
        socket.setdefaulttimeout(2)
        s = socket.socket()
        s.connect((ip, port))
        s.send(b"GET / HTTP/1.0\r\n\r\n")
        data = []
        while chunk := s.recv(1024):
            data.append(chunk)
        page = b''.join(data)
        return page.decode()
    except:
        return


def scan_port(host, port, timeout=1):

    from scapy.all import RandShort, IP, TCP, sr1, sr

    dst_ip = resolve(host)
    dst_port = port
    src_port = RandShort()

    # tcp_connect_scan
    resp = sr1(
        IP(dst = dst_ip) / TCP(sport=src_port, dport=dst_port, flags="S"),
        timeout=timeout
    )

    if resp is None:
        return 'closed'
    elif resp.haslayer(TCP):
        if resp.getlayer(TCP).flags == 0x12:
            send_rst = sr(
                IP(dst=dst_ip) / TCP(sport=src_port, dport=dst_port, flags="AR"),
                timeout=timeout
            )
            return 'open'
        elif resp.getlayer(TCP).flags == 0x14:
            return 'closed'
        else:
            return "unknown situation: tcp"
    else:
        return "unknown situation: resp"

host = 'neverssl.com'

# todo: banner grabbing

ports = range(20, 2223)
with ThreadPoolExecutor(max_workers=128) as executor:
    futures = []
    for port in ports:
        future = executor.submit(scan_port, host, port)
        future.port = port
        future.host = host
        futures.append(future)

results = []
for future in as_completed(futures):
    try:
        result = (future.host, future.port, future.result())
    except Exception as e:
        print(f"Got exception: {e!r}")
        result = None
    results.append(result)

opens = sorted((host, port) for (host, port, state) in results if state == 'open')

