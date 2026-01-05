#!/usr/bin/env python3

from multiprocessing.managers import BaseManager

class QueueManager(BaseManager):
    pass

QueueManager.register('get_queue')
m = QueueManager(address=('jaynes', 50000), authkey=b'abracadabra')
m.connect()
queue = m.get_queue()
item = queue.get()
print(item)
