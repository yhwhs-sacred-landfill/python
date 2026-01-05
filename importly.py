#!/usr/bin/env python3

import re
import sys
import bs4
import requests
import importlib
sys.modules.pop('google', None)

class MyFinder:

    def find_module(self, fullname, paths_for_packages):
        print('finder', fullname, paths_for_packages)
        if re.match('^http.*', fullname):
            filename = 'internet'
            return MyLoader(filename)
        else:
            return None

class MyLoader:

    def __init__(self, filename):
        self.filename = filename

    def load_module(self, fullname):
        begin, middle, end = fullname.split('_')
        url = f"{begin}://{middle}.{end}"
        page = requests.get(url).content.decode()
        soup = bs4.BeautifulSoup(page, 'html.parser')
        # mod = importlib.types.ModuleType(fullname)
        mod = soup
        mod.__file__ = self.filename
        mod.__loader__ = self
        mod.page = page
        mod.soup = soup
        sys.modules[fullname] = mod
        print('loader', fullname, self.filename)
        return mod

sys.meta_path.insert(0, MyFinder())

import math
import threading
import xml.sax
import http_pants_com
import http_alphatrai_com

