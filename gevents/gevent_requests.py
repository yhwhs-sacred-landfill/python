import gevent
import gevent.monkey
gevent.monkey.patch_all()

import requests

def get(url):
    return requests.get(url).content.decode().strip()

urls = ['https://icanhazip.com']*10
coros = [gevent.spawn(get, url) for url in urls]
results = gevent.joinall(coros)
results = [r.get() for r in results]
print(results)
