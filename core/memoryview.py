#!/usr/bin/python3

m = memoryview(b"cake")
print("m.readonly == %s" % m.readonly)
print("m.itemsize == %s" % m.itemsize)
print("m.nbytes   == %s" % m.nbytes)
print("m.ndim     == %s" % m.ndim)
print("m.shape    == %s" % m.shape)
print("m.tolist() == %s" % m.tolist())
print("m.obj      == %s" % m.obj)
