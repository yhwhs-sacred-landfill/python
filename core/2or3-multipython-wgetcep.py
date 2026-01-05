#!/usr/bin/python

# Do conditional imports to work with both python2 and python3
import os, sys
from bs4 import BeautifulSoup
if   sys.version_info[0] == 2: from urllib         import urlopen, urlretrieve
elif sys.version_info[0] == 3: from urllib.request import urlopen, urlretrieve
print("Using python " + '.'.join(map(str, sys.version_info[0:3])))

def jumpIntoSandbox(dest):
    if not os.path.exists(dest):
        os.mkdir(dest)
        os.chdir(dest)
    else:
        print("Directory " + dest + " already exists. Exiting.")
        exit
    return

def getLinksFromUrl(url):
    page = urlopen(url).read()
    soup = BeautifulSoup(page)
    linkstems = map(lambda x: x.get('href'), soup.find_all('a'))
    links = map(lambda x: url + '/' + x, linkstems)
    return links

def downloadFilesFromLinks(filetype, links):
    try: 
        for link in links:
            if filetype in link:
                print("Getting file " + link)
                filename = link.split('/')[-1]
                urlretrieve(link, filename)
    except KeyboardInterrupt:
        print('Interrupt received. Cleaning up.')
        os.chdir(dest)
        files = [file for file in os.listdir(dest) if filetype in file]
        [cmd for cmd in map(lambda f: os.remove(f), files)]
        os.rmdir(dest)

dest = os.getcwd() + '/' + 'files'
filetype = '.pdf'
url = 'http://www.cep.ucsb.edu/papers'
jumpIntoSandbox(dest)
links = getLinksFromUrl(url)
downloadFilesFromLinks(filetype, links)

