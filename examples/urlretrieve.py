#!/usr/bin/env python

import os, sys

try:                from urllib import urlretrieve    
except ImportError: from urllib.request import urlretrieve

url = 'http://www.google.com'
filename = 'file.html'
files = [(url, filename)]

urlretrieve(url)


