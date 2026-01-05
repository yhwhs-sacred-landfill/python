#!/usr/bin/python3

def obj2names(obj):
    return [k for k,v in globals().items() if v is obj]
print(obj2names(obj2names))
