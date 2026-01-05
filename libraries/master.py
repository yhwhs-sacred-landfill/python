#!/usr/bin/env python2


# hashlib
import hashlib
hashlib.algorithms
hashlib.md5('cake').hexdigest()
hashlib.sha256('cake').hexdigest()
hashlib.sha512(open('TODAY').read()).hexdigest()


# base64
import base64
infile  = open('TODAY','r')
outfile = open('BASE64','w')
base64.encode(infile, outfile)
infile.close()
outfile.close()


# bz2
import bz2
filename = 'TESTING'
compressor = bz2.BZ2Compressor()
compressor.compress(open(filename).read().encode('utf-8'))
f = open(filename + '.bz2', 'wb')
f.write(compressor.flush())
f.close()


# ezpyinline
import ezpyinline
sourcecode="""
    double adder(double a, double b) {
        return a + b;
    }
"""
binary = ezpyinline.PyInline.build(code=sourcecode, language="C")
binary.adder(4.5, 5.5)


# socket
import socket
socket.gethostname()
socket.gethostbyname('google.com')
s = socket.socket()
s.connect(('ftp.gnu.org', 21))
s.recv(1024)
s.send('anonymous\r\n')
s.recv(1024)
s.close()


# urllib
import urllib
url = 'http://www.google.com'
page = urllib.urlopen(url).read()
urllib.urlretrieve(url, 'index.html')


# bs4.BeautifulSoup
import urllib
from bs4 import BeautifulSoup
url = 'http://www.google.com'
page = urllib.urlopen(url).read()
soup = BeautifulSoup(page)
soup.find_all('a')
soup.find_all('a', class_='gb4')
soup.find_all('a', {'class':'gb4'})
s = soup.find('a', class_='gb4')
s = s.findNext(); print(s)
s = s.findParent(); print(s)
s = s.findChild(); print(s)


# bs4.UnicodeDammit
from bs4 import UnicodeDammit   # unknown encoding -> unicode
dammit = UnicodeDammit("Sacr\xc3\xa9 bleu!")
print(dammit.unicode_markup)    # Sacré bleu!
dammit.original_encoding        # 'utf-8'


# pexpect
import pexpect
PROMPT = ['\$ ', '> ', '>>> ', '# ', '00m ']
user = 'jason'
host = 'turing'
password = raw_input('Gimmie the password: ')
cmd = 'cowsay It worked'
child = pexpect.spawn('ssh ' + user + '@' + host)
child.expect([pexpect.TIMEOUT, '[P|p]assword:'])
child.sendline(password)
child.expect(PROMPT)
child.sendline(cmd)
child.expect(PROMPT)
print child.before


# pxssh
try: import pxssh
except: import pexpect.pxssh as pxssh
host='Turing'
user='jason'
password=raw_input('Password: ')
"""This miniscript checks if login works"""
s = pxssh.pxssh()
s.login(host, user, password, port=22)
"""This miniscript lets you send commands"""
cmd = 'cowsay It worked'
child = pxssh.pxssh()
child.login(host, user, password)
child.sendline(cmd)
child.prompt()
print child.before


# random
import random
numbits = 10
x = bin(random.getrandbits(numbits))[2:]
ones = 0
for digit in range(0,len(x)):
    if x[digit] == '1':
        ones += 1
print ones


# raise
for n in range(-10,10): 
    try: 
        print 1.0/n
    except: 
        raise IndexError(n)


# sched
import sched, time
s = sched.scheduler(time.time, time.sleep)
def print_time():
    print "From print_time", time.time()
def print_some_times():
    print time.time()
    s.enter(5, 1, print_time(), ())
    s.enter(10, 1, print_time(), ())
    s.run()
    print time.time()
print_some_times()


# shutil
import shutil, os 
os.mkdir('folder')
os.chdir('folder')
os.mkdir('inside')
os.system('for i in {1..9}; do echo "cake" > inside/${i}; done')
shutil.rmtree('inside')


# cmd
import cmd 
shell = cmd.Cmd()       # The cmd.Cmd class is a generic interface to line-based interpreters.
shell.<tabcompletion>   # Look at shell.<tabcompletion> in iPython
