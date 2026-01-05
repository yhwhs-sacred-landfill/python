#!/usr/bin/env python3

import os
import sys
import select
import socket

def main(argv):
    if argv.count('--fd'):

        def child(ws):
            for n, w in enumerate(ws):
                with os.fdopen(w, 'w') as fp:
                    fp.write(f'hello to file descriptor: {w}')

        i = argv.index('--fd') + 1
        ws = map(int, argv[i].split(','))
        child(ws)
        sys.exit(0)

    from line_profiler import LineProfiler
    lp = LineProfiler()

    @lp
    def parent(r, w):
        if hasattr(r, 'fileno'):
            r = r.fileno()
        if hasattr(w, 'fileno'):
            w = w.fileno()
        if pid := os.fork():
            os.close(w)
            return r
        else:
            os.close(r)
            os.set_inheritable(w, True)
            print(f"child before exec: passing {w}")
            path = os.path.abspath(sys.argv[0])
            os.execl(path, 'child', '--fd', f'{w}')

    @lp
    def doparent():
        rs = []
        ps = []
        for n in range(100):
            r = parent(*(p := os.pipe()))
            rs.append(r)
            ps.append(p)

            # need to keep reference to the socket around
            r = parent(*(p := socket.socketpair()))
            rs.append(r)
            ps.append(p)

        while rs:
            rfs, wfs, efs = select.select(rs, [], rs)
            for r in rfs:
                with os.fdopen(r, 'r') as fp:
                    print(fp.read())
                rs.remove(r)

    doparent()
    lp.print_stats()

if __name__ == '__main__':

    main(sys.argv)
