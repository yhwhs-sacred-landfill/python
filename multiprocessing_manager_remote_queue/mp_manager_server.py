#!/usr/bin/env python3

import queue
from multiprocessing.managers import BaseManager
q = queue.Queue()

class QueueManager(BaseManager):
    pass

def get_queue():
    return q

QueueManager.register('get_queue', callable=get_queue)
m = QueueManager(address=('', 50000), authkey=b'abracadabra')
s = m.get_server()
s.serve_forever()

