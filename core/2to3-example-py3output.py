#!/usr/bin/python3

import os, urllib.request, urllib.parse, urllib.error, wget
from bs4 import BeautifulSoup

def jumpIntoSandbox(dest):
    if not os.path.exists(dest):
        os.mkdir(dest)
        os.chdir(dest)
    else:
        print("Directory " + dest + " already exists. Exiting.")
        exit
    return

def getLinksFromUrl(url):
    page = urllib.request.urlopen(url).read()
    soup = BeautifulSoup(page)
    linkstems = [x.get('href') for x in soup.find_all('a')]
    links = [url + '/' + x for x in linkstems]
    return links

def downloadFilesFromLinks(filetype, links):
    for link in links:
        if ('.'+filetype) in link:
            print("Getting file " + link)
            wget.download( link )

dest = 'files'
jumpIntoSandbox(dest)

url = 'http://www.cep.ucsb.edu/papers'
links = getLinksFromUrl(url)

filetype = 'pdf'
downloadFilesFromLinks(filetype, links)

