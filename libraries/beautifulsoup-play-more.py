#!/usr/bin/python3

import os, sys, re, glob
from bs4 import BeautifulSoup
from urllib.request import urlopen

url = 'http://www.google.com'
page = urlopen(url).read().decode()
soup = BeautifulSoup(page)

# Find all the links
soup.find_all('a')

# Find all the links whose class is 
soup.find_all('a', attrs = {'class':'gb1'})

# Find all the links whose class matches the regex 'gb[0-9]'
soup.find_all('a', attrs = {'class':re.compile('gb[0-9]')})

# Find all the relative links
soup.find_all('a', attrs = {'href':re.compile('^/.*')})

# Find all the non-relative links
soup.find_all('a', attrs = {'href':re.compile('^[^/].*')})

# The soup object's __call__ executes find_all.
soup('a', attrs = {'href':re.compile('^[^/].*')})

# The objects returned by find_all have a nice interface
nodes = soup('a', attrs = {'href':re.compile('^https?://.*')})
node = nodes[0]
node.has_attr('href')   # True
node.has_attr('boop')   # False
node.attrs              # {'class': ['gb1'], 'href': '<link>'}
node.get_text()         # 'Images'

# Find all links whose text is 'Images'
soup.find_all('a', text = 'Images')

# Find all nodes whose text is 'Images'
soup.find_all(True, text = 'Images')

# Walk the tree
node = soup.find_all('a', text = 'Images')[0]
parents = list(node.parents)[0] # Each list item is one generation higher
print(parents.prettify())
siblings = list(parents.children)
siblings = list(set(siblings))

node.find_next_siblings()

node.previous
node.previous.previous
node.previous.previous.previous
