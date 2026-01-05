#!./python3

import os
import sys
import atexit
import socket
import itertools
import threading

class Socket:

    _ids = itertools.count()
    _ipv4_ports = itertools.count(10000)

    def __init__(self, family, kind, protocol):

        self.family = family
        self.kind = kind
        self.protocol = protocol

        self.familynum  = getattr(socket, family, -1)
        self.kindnum    = getattr(socket, kind, -1)
        self.protonum   = getattr(socket, protocol, -1)

        self.initargs = (self.family, self.kind, self.protocol)

        self._can_join = threading.Event()
        self._has_client = threading.Event()
        self._has_server = threading.Event()

        self.n = self._new_id()

        self._failed = None
        self._done = False

        self.handlers = []
        self.msgsize = 512

        try:
            self.socket = socket.socket(self.familynum, self.kindnum, self.protonum)
            print(f"[+] {self.n:02d}: Created socket of type {self.initargs}")
        except BaseException as e:
            print(f"[-] {self.n:02d}: Couldn't create socket {self.initargs}")
            self._where = 'create'
            self._failed = (self._where, e)
            print(self._where, type(e), e)
            raise e from None

    def _new_id(self):
        return next(self._ids)

    def _new_unix_addr(self):
        addr = f'unix{self.n}.socket'
        def _remove_unix_addr():
            try:    os.remove(addr)
            except: print(f"Couldn't remove {addr}")
        atexit.register(_remove_unix_addr)
        return addr

    def _new_ipv4_port(self):
        return next(self._ipv4_ports)

    def get_new_address(self):
        if self.family == 'AF_INET':
            addr = ('127.0.0.1', self._new_ipv4_port())
            # addr = ('192.168.7.255', 1)
            # addr = ('192.168.4.56', self._new_ipv4_port())
        elif family == 'AF_UNIX':
            addr = self._new_unix_addr()
        elif family == 'AF_PACKET':
            addr = ('wlan0', 0)
        else:
            raise TypeError(self.family, self.kind)
        return addr

    def setoptions(self):
        try:
            self.socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        except:
            pass
        try:
            self.socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEPORT, 1)
        except:
            pass

    def bind(self, addr):
        try:
            self.socket.bind(addr)
            self.addr = addr
            print(f"[+] {self.n:02d}: Bound socket of type ({self.family}, {self.kind}) "
                  f"to {addr}")
        except BaseException as e:
            print(f"[-] {self.n:02d}: Couldn't bind socket ({self.family}, {self.kind}) "
                  f"to {addr}")
            self._where = 'bind'
            self._failed = (self._where, e)
            print(self._where, type(e), e)
            raise e from None

    def setnonblocking(self):
        try:
            self.socket.setblocking(0)
            print(f"[+] Socket set nonblocking!!: {self.initargs}")
        except BaseException as e:
            print(f"[-] Couldn't set nonblocking: {self.initargs}")
            # Not a critical error, keep going


    def listen(self, backlog=1):
        try:
            self.socket.listen(backlog)
            print(f"[+] Socket listening on {self.addr}: {self.initargs}")
        except BaseException as e:
            print(f"[-] Could not listen on {self.addr}: {self.initargs}")
            #self._where = 'listen'
            #self._failed = (self._where, e)
            #print(self._where, type(e), e)
            #raise e from None


    def run_server(self):
        self.socket.settimeout(0)

        # TODO: this is a SOCK_STREAM / TCP pattern.
        # write another for SOCK_DGRAM / UDP.

        while not self._done:
            try:
                client, addr = self.socket.accept()
            except socket.timeout:
                # when timeout > 0
                continue
            except BlockingIOError:
                # when timeout = 0
                continue
            except BaseException as e:
                print(f"[-] Server noaccept {self.addr}: {self.initargs}")
                self._where = 'run_server'
                self._failed = (self._where, e)
                print(self._where, type(e), e)
                self._done = True
            else:
                print(f"[+] Server accepted {self.addr}: addr={addr}, {self.initargs}")
                handler = threading.Thread(
                    target=self.run_server_client_handler, args=(client, addr)
                )
                handler.start()
                self.handlers.append(handler)
        print(f"[+] Server done: {self.initargs}")

    def run_client(self):
        try:
            client = socket.socket(self.familynum, self.kindnum)
            client.connect(self.addr)
            print(f"[+] Client connected to {self.addr}: {self.initargs}")
            msg = f"Hello from client: {self.n}"
            client.send(msg.encode())
            print(f"[+] Client sent {msg!r}: {self.initargs}")
            resp = client.recv(self.msgsize).decode()
            print(f"[+] Client got {resp!r}: {self.initargs}")
        except BaseException as e:
            print(f"[-] Couldn't connect to {self.addr}: {self.initargs}")
            self._where = 'run_client'
            self._failed = (self._where, e)
            print(self._where, type(e), e)
            raise e from None
        self.shutdown_server()
        print(f"[+] Client done: {self.initargs}")

    def run_server_client_handler(self, csock, addr):
        msg = csock.recv(self.msgsize).decode()
        print(f"[+] Server's client_handler got: {msg}")
        num = msg.split(':')[1].strip()
        resp = f"Hello from server to client: {num}"
        csock.send(resp.encode())
        print(f"[+] Server's client_handler sent: {resp}")

    def run_server_thread(self):
        self.server = threading.Thread(target=self.run_server)
        self.server.start()
        self._has_server.set()

    def run_client_thread(self):
        self.client = threading.Thread(target=self.run_client)
        self.client.start()
        self._has_client.set()

    def run_client_and_server_threads(self):
        self.run_server_thread()
        self.run_client_thread()
        self._has_client.wait()
        self._has_server.wait()
        self._can_join.set()

    def join(self):
        self._can_join.wait()
        print(f"[+] Running event set, now joining {self.addr}: {self.initargs}")
        self.client.join()
        print(f"[+] Client joined {self.addr}: {self.initargs}")
        [handler.join() for handler in self.handlers]
        print(f"[+] Handlers joined {self.addr}: {self.initargs}")
        self.server.join()
        print(f"[+] Server joined {self.addr}: {self.initargs}")

    def shutdown_server(self):
        self._done = True

print("MULTI SOCKET FAMILY AND TYPE EXAMPLE")
print("====================================")

families = [
    'AF_INET',
    'AF_UNIX',
    'AF_PACKET',
    #'DEFAULT', # maps to -1
]

kinds = [
    'SOCK_STREAM',
    'SOCK_DGRAM',
    'SOCK_RAW',
    #'SOCK_RDM',
    #'SOCK_CLOEXEC',
    'SOCK_SEQPACKET',
    #'SOCK_NONBLOCK',
    #'DEFAULT',
]

protocols = [
    'IPPROTO_TCP',
    'IPPROTO_UDP',
    #'IPPROTO_RAW',
    #'IPPROTO_NONE',
    #'IPPROTO_FRAGMENT',
    #'IPPROTO_ICMP',
    #'IPPROTO_ROUTING',
    #'IPPROTO_UDPLITE',
    'DEFAULT',
]

sockets = []

for family, kind, protocol in itertools.product(families, kinds, protocols):
    print(f"socket family: {family}, socket type: {kind}, protocol: {protocol}")
    try:
        sock = Socket(family, kind, protocol)
        sock.setoptions()
        addr = sock.get_new_address()
        sock.bind(addr)
        sock.listen()
        sock.run_client_and_server_threads()
        sock.join()
        sockets.append(sock)
    except BaseException as e:
        print('Exception', family, kind, type(e), e)
        continue
    finally:
        print("====================================")


print(f"""
###############
### Summary ###
###############

The following (family, type, protocol) combinations worked
""")

for sock in sockets:
    initargs = sock.initargs
    if not sock._failed:
        print(f"{initargs}")

