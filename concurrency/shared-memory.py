#!/usr/bin/python3

from multiprocessing import Process, Value, Array

def f(n, a):
    n.value = 3
    for i in range(len(a)):
        a[i] = a[i]**2

num = Value('d', 0.0)           # d is for double
arr = Array('i', range(10))     # i is for int

print("Before running the process, we have:")
print("num.value = %s" % num.value)
print("arr[:] = %s\n" % arr[:])

p = Process(target=f, args=(num, arr))
p.start()
p.join()

print("After running the process, we have:")
print("num.value = %s" % num.value)
print("arr[:] = %s" % arr[:])
