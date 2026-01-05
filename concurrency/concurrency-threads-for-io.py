#!/usr/bin/python3

import time
import requests
import threading

urls = ['http://icanhazip.com' for _ in range(1000)]

results = {}

def fetch(n, url, attempt = 0):

    if attempt > 100:
        print(f"Url {url} failed too many times. Bailing.")
        return None

    try:
        page = requests.get(url, timeout = 1).content.decode()
        results.setdefault(n, page)
        print(f'[{n}] Fetched url {url}')
        return page
    except:
        return fetch(n, url, attempt = attempt + 1)

ts = [threading.Thread(target = fetch, args = (n, url)) for n, url in enumerate(urls)]

before = time.time()

[t.start() for t in ts]
[t.join() for t in ts]

after = time.time()

duration = after - before
print(f"Fetching {len(urls)} urls took {duration}s")

# __import__('IPython').embed()

print(results)

# At this point, "results" contains all the results,
# since we used the "setdefault" dictionary builtin,
# which happens to be threadsafe. :P
