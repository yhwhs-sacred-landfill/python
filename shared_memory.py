#!/usr/bin/python3

import os
import time
import struct
import random
import textwrap
import collections
import multiprocessing as mp
import multiprocessing.synchronize
import multiprocessing.shared_memory as shared_memory

class colors:

    black  = "\033[01;30m"
    red    = "\033[01;31m"
    green  = "\033[01;32m"
    yellow = "\033[01;33m"
    blue   = "\033[01;34m"
    purple = "\033[01;35m"
    cyan   = "\033[01;36m"
    gray   = "\033[01;37m"
    white  = "\033[01;39m"

    light_black  = "\033[00;30m"
    light_red    = "\033[00;31m"
    light_green  = "\033[00;32m"
    light_yellow = "\033[00;33m"
    light_blue   = "\033[00;34m"
    light_purple = "\033[00;35m"
    light_cyan   = "\033[00;36m"
    light_gray   = "\033[00;37m"
    light_white  = "\033[00;39m"

    end = "\033[00m"

person_colors = {
    'Hitler': colors.green,
    'Gandhi': colors.blue,
    'Guido':  colors.red,
}

class Lock(mp.synchronize.Lock):

    def __init__(self, *args, **kwargs):
        ctx = kwargs.get('ctx')
        super().__init__(*args, **kwargs, ctx = ctx)

    def __enter__(self, *args, **kwargs):
        #print(f"Acquiring lock", print(dir(self)))
        super().__enter__(*args, **kwargs)

    def __exit__(self, *args, **kwargs):
        #print(f"Releasing lock")
        super().__exit__(*args, **kwargs)


class Person:

    def __init__(self, name, age, sex, birth, lifetime):
        self.name = name.decode().rstrip('\x00')
        self.age = age
        self.sex = sex
        self.birth = birth
        self.lifetime = lifetime
        self._color = person_colors.get(self.name) or colors.light_yellow

    @property
    def color(self):
        if self.alive:
            return self._color
        else:
            return colors.light_black

    @property
    def alive(self):
        dead = (time.time() - self.birth) > self.lifetime
        return not dead

    def __bool__(self):
        return bool(self.name)

    def __repr__(self):
        if not self:
            return 'Nobody()'
        else:
            cls = self.__class__.__name__
            return f"{self.color}{cls}({self.name}, {self.age}, {self.sex}){colors.end}"


def write_worker(shm):

    while True:

        time.sleep(0.5)

        slot_num = random.randint(0, NUM_SLOTS-1)
        current_struct = struct.unpack_from(STRUCT_FORMAT, shm.buf, offset = slot_num*STRUCT_SIZE)
        current_resident = Person(*current_struct)
        if current_resident and current_resident.alive:
            continue

        person = random.choice(people)

        birth = time.time()
        lifetime = random.uniform(3, 7)
        struct_bytes = struct.pack(STRUCT_FORMAT, *person, birth, lifetime)

        with locks[slot_num]:
            start_loc = slot_num*STRUCT_SIZE
            end_loc = (slot_num+1)*STRUCT_SIZE
            shm.buf[start_loc:end_loc] = struct_bytes


def read_worker(shm, show_binary = True):

    separator = lambda: print(f"="*42)

    while True:

        os.system('clear')

        separator()

        objects = []
        offset = 0
        for n, lock in enumerate(locks):
            with lock:
                offset = n*STRUCT_SIZE
                current_struct = struct.unpack_from(STRUCT_FORMAT, shm.buf, offset = offset)
                current_object = Person(*current_struct)
                objects.append(current_object)
        for o in objects:
            print(o)

        separator()

        if show_binary:
            hex_view = '\n'.join(textwrap.wrap(shm.buf.hex(), 100))
            print(hex_view)
            separator()

        time.sleep(0.1)


STRUCT_FORMAT = '<16sH?dd'
STRUCT_SIZE = struct.calcsize(STRUCT_FORMAT)
BUFFER_SIZE = 1024
NUM_SLOTS = BUFFER_SIZE//STRUCT_SIZE
locks = [Lock() for _ in range(NUM_SLOTS)]


# (name, age, sex)
people = [
    (b'Hitler', 32, True),
    (b'Gandhi', 27, False),
    (b'Guido', 24, True),
]

shm = shared_memory.SharedMemory(create = True, size = BUFFER_SIZE)

num_write_workers = 4
num_read_workers = 1
writers = [mp.Process(target = write_worker, args = (shm,)) for n in range(num_write_workers)]
readers = [mp.Process(target = read_worker, args = (shm,)) for n in range(num_read_workers)]

[p.start() for p in writers]
[p.start() for p in readers]


