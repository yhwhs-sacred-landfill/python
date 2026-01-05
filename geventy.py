#!/usr/bin/env python3

"""
    Note: this file works best if the file
    sitecustomize.py in your site-packages
    directory contains the following lines

    import gevent.monkey
    gevent.monkey.patch_all()
"""

import gevent.monkey
gevent.monkey.patch_all()

import os
import sys
import slang
import gevent
import requests

def download(url):
    result = requests.get(url).content.decode()
    print(result)
    return result

def gmap(func, args):
    coros = [gevent.spawn(func, arg) for arg in args]
    gevent.joinall(coros)
    results = [coro.get() for coro in coros]
    return results


url = 'https://google.com'
args = [url]*1000

with slang.Timing():
    results = gmap(download, args)
