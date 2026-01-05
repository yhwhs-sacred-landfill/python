#!/usr/bin/env python3

# establish a ssh tunnel
import os
from pathos.core import connect
from pathos.pp import ParallelPool

tunnel = connect('jaynes', port=22)
# Tunnel('-q -N -L 35170:jaynes:22 jaynes')
# tunnel._lport
# tunnel._rport

lport = tunnel._lport
lhost = 'localhost'

# define some function to run in parallel
def distributed(n):
    import os
    return os.popen('hostname').read()

# build a pool of servers and execute the parallel map
remote_machine_cpus = 2
total_cpus = os.cpu_count() + remote_machine_cpus
pool = ParallelPool(total_cpus, servers=(f'{lhost}:{lport}',))
# print(pool.servers)

results = pool.map(distributed, range(10))
print(results)
