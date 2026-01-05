#!/usr/bin/env python3

import os
import sys
import socket

def child(ws):
    for n, w in enumerate(ws):
        with os.fdopen(w, 'w') as fp:
            fp.write(f'hello to file descriptor: {w}')

def parent(r, w):
    if hasattr(r, 'fileno'):
        r = r.fileno()
    if hasattr(w, 'fileno'):
        w = w.fileno()
    if pid := os.fork():
        os.close(w)
        with os.fdopen(r, 'r') as fp:
            msg = fp.read()
        wpid, wsts = os.waitpid(pid, 0)
        assert wpid == pid
        return msg
    else:
        os.close(r)
        os.set_inheritable(w, True)
        print(f"child before exec: passing {w}")
        path = os.path.abspath(sys.argv[0])
        os.execl(path, 'child', '--fd', f'{w}')

def main(argv):
    if argv.count('--fd'):
        i = argv.index('--fd') + 1
        ws = map(int, argv[i].split(','))
        child(ws)
    else:
        for n in range(100):
            r, w = os.pipe()
            msg1 = parent(r, w)
            print(msg1)

            r, w = socket.socketpair()
            msg2 = parent(r, w)
            print(msg2)
            del r, w # this is 100% required!

if __name__ == '__main__':

    main(sys.argv)
