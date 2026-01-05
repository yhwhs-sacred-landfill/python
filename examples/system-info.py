#!/usr/bin/env python3

import os, sys, re, subprocess
from subprocess import Popen, PIPE

lines = re.findall('^class (?!Output)[^:]*:',open('sysinfo').read(),re.M)
lines = map(lambda x: re.sub('class ', '', x), lines)
lines = map(lambda x: re.sub(':'     , '', x), lines)
output = [str(line) for line in lines]

output = ['Hostname', 'User', 'Distro', 'Kernel', 'Terminal', 'CPU']

processes = subprocess.check_output(( 
            'ps', '-u', os.getenv('USER'), '-o', 'comm' 
            )).decode('utf8').split('\n')

logo = """
               +                {results[0]}
               #                {results[1]}
              ###               {results[2]}
             #####              {results[3]}
             ######             {results[4]}
            ; #####;            {results[5]}
           +##.#####            {results[6]}
          +##########           {results[7]}
         #############;         {results[8]}
        ###############+        {results[9]}
       #######   #######        {results[10]}
     .######;     ;###;`".      {results[11]}
    .#######;     ;#####.       {results[12]}
    #########.   .########`     {results[13]}
   ######'           '######    {results[14]}
  ;####                 ####;   {results[15]}
  ##'                     '##   {results[16]} 
 #'                         `#  {results[17]}
"""

class Output:
    numlines = len(re.findall(
                    'def __init__', open(sys.argv[0]).read()
                    )) - 2

    results  = []
    logolength = len(re.findall('{results\[.*\]}', 
                    open(sys.argv[0]).read()))
    results += ['']*(logolength - numlines)

    def __init__(self):
        pass

    def append(self, item):
        self.results.append('%s: %s' % (item.key, item.value))

    def display(self):
        print(logo.format(results = self.results))


class Hostname:
    def __init__(self):
        hostname = open('/etc/hostname').read().strip()
        self.key = 'Hostname'
        self.value = hostname

class User:
    def __init__(self):
        self.key = 'User'
        self.value = os.getenv('USER')

class Distro:
    def __init__(self):
        if os.path.exists('/etc/pacman.d'):
            distro = 'Arch Linux'
        elif os.path.exists('/etc/portage'):
            distro = 'Gentoo'
        elif os.path.exists('/etc/lfs-release'):
            distro = 'Linux from Scratch'
        else:
            distro = 'Unknown'
        self.key = 'Distro'
        self.value = distro

class Kernel:
    def __init__(self):
        uname = subprocess.check_output(('uname', '-a')).decode('utf8')
        kernel = str(uname.split(' ')[0])
        self.key = 'Kernel'
        self.value = kernel

class Terminal:
    def __init__(self):
        terminal = os.getenv('COLORTERM')
        if terminal == None:
            terminal = os.getenv('TERM')
        self.key = 'Terminal'
        self.value = terminal

class CPU:
    def __init__(self):
        info = open('/proc/cpuinfo').readlines()[4].strip()
        cpu = info.replace('model name\t: ', '')
        self.key = 'CPU'
        self.value = cpu

classes = {
 'Hostname': Hostname,
 'User': User,
 'Distro': Distro,
 'Kernel': Kernel,
 'Terminal': Terminal,
 'CPU': CPU
}

out = Output()
for x in output:
    out.append(classes[x]())
out.display()
    








