#!/usr/bin/python3

# How to deal with csv files

import os, sys, re, glob

colors = type('', (), dict(
    bla='\033[01;30m',
    red='\033[01;31m',
    gre='\033[01;32m',
    yel='\033[01;33m',
    blu='\033[01;34m',
    pur='\033[01;35m',
    cya='\033[01;36m',
    gra='\033[01;37m',
    whi='\033[01;39m',
    end='\033[00m',
))

def debug(*args, **kwargs):
    c = colors
    newargs = list(args)
    colon = newargs[0].find(':')
    if colon != -1:
        before = newargs[0][:colon]
        after  = newargs[0][colon:]
        newargs[0] = "%s%s%s%s" % (c.gre, before, c.whi, after)
    newargs[0] = "{0}[{1}*{0}] {1}{2}{3}".format(
        c.blu, c.whi, newargs[0], c.end
    )
    newargs = tuple(newargs)
    print(*newargs, **kwargs)

def enter_dir(dirname):
    if not os.path.isdir(dirname): os.mkdir(dirname)
    os.chdir(dirname)

class CSV:
    def __init__(self, filename,
                 sepchar        = ',', 
                 lowercaseKeys  = False,
                 header         = None
        ):
        self.lowercaseKeys  = lowercaseKeys

        fp = open(filename, 'r')
        self.raw_file       = fp.read().strip()
        self.raw_lines_all  = self.raw_file.split('\n')
        self.raw_header     = self.raw_lines_all[0]
        self.raw_lines      = self.raw_lines_all[1:]

        self.header         = self.raw_header.split(sepchar) \
                                if header == None else header

        self.rows           = [l.split(sepchar) for l in self.raw_lines]
        self.ncols          = len(self.header)
        self.nrows          = len(self.rows)

        assert(len(self.header) == len(self.rows[0]))

        self.dicts          = []
        for row in self.rows:
            line = self.__line_to_dict(row, self.header)
            self.dicts.append(line)

        fp.close()

    def __line_to_dict(self, row, header):
        line_dict = {}
        for i in range(len(header)):
            key  = header[i].lower() if self.lowercaseKeys else header[i]
            val = row[i]

            # strip off trailing quotes
            key = key.strip('"')
            val = val.strip('"')

            # try to coerce the cell to an int
            try:    val = int(val)
            except: pass

            # set strings to corresponding python constants
            if val == "True":   val = True
            if val == "False":  val = False

            # register our key:val pair in the dict
            line_dict[key] = val
        return line_dict

