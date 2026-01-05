#!/usr/bin/python3

###########################################################
### This file is meant to be treated less like a module ###
### and more like a ~/.bashrc, so this is one rare case ###
### where "from module import *" is the intended usage. ###
###########################################################

# Python 2 needs to die already, but a lot of libraries are still
# using it. Make things better if we have to use 2 instead of 3.
from __future__ import division
from __future__ import generators
from __future__ import nested_scopes
from __future__ import print_function
from __future__ import with_statement
from __future__ import absolute_import
from __future__ import unicode_literals

import os
import re
import sys
import six
import math
import glob
import copy
import types
import shutil
import random
import inspect
#import argparse
#import traceback
#import itertools
#import functools
#import collections
#import numpy as np
import multiprocessing as mp
#from matplotlib import pyplot as plt

version = sys.version_info.major
if   version == 3: from urllib.request import urlopen
elif version == 2: from urllib import urlopen

# Aliases for interactive sessions.
# The list versions are better for experimentation.
# The iterators are better in working programs.
lzip        = lambda *args: list(zip(*args))
lmap        = lambda f, l:  list(map(f, l))
lfilter     = lambda f, l:  list(filter(f, l))
lrange      = lambda *args: list(range(*args))
lenumerate  = lambda *args: list(enumerate(*args))
rangelen    = lambda obj:   list(range(len(obj))) # enumerate is better


#####################################
### ALIASES (FOR USE IN IMPORT *) ###
#####################################
ips     = lambda obj: print(inspect.getsource(obj))
igs     = inspect.getsource
igf     = inspect.getfile
isig    = inspect.signature \
          if (version == 3) \
          else lambda func: six.exec_('raise NotImplementedError')

#######################
### MULTIPROCESSING ###
#######################

class JProcess(mp.Process):
    """Basically just a process with a queue and a list attached"""
    lock = mp.Semaphore(mp.cpu_count())

    def __init__(self, target = None, args = (), name = None):
        mp.Process.__init__(self, target = target, args = args)
        self.target  = target
        self.queue   = mp.Queue()
        self.results = []
        if name: self.name = name

#############
### TYPES ###
#############
class Namespace(dict):
    def __init__(self, *args, **kwargs):
        if version == 3: super().__init__(*args, **kwargs)
        if version == 2: super(type(self), self).__init__(*args,**kwargs)
        for k,v in self.items(): setattr(self, k, v)

class Attrdict:
    """A class for which (g|s)etitem == (g|s)etattr"""
    __getitem__ = lambda self, k:    getattr(self, k)
    __setitem__ = lambda self, k, v: setattr(self, k, v)
    __repr__    = lambda self:       repr(self.__dict__)
    __str__     = lambda self:       str(self.__dict__)
    def __init__(self, **kwargs):
        for k,v in kwargs.items():
            setattr(self, k, v)

class List(list):
    def map(self, f):    return list(map(f, self))
    def filter(self, f): return list(filter(f, self))

#####################
### INTROSPECTION ###
#####################

def visible(obj):
    """Returns the "non-hidden" parts of an object."""
    if   isinstance(obj, dict):
        return {k:v for k,v in obj.items() if k[0] != '_'}
    elif isinstance(obj, (tuple, list, set)):
        return type(obj)([x for x in obj if x[0] != '_'])
    else: raise NotImplementedError("Can't filter this by visibility")


# This could almost certainly be improved by removing the
# global search at the beginning, and walking up the stack until
# we find a name or set of names (or something like that)
# Also, we'd want to exclude the names of function arguments,
# and favor other names
def obj2names(obj):
    """Returns a list of all the global names for an object"""
    names = [k for k,v in globals().items() if v is obj]
    if not names:
        depth = 1   # Jump into the parent stackframe
        frame = inspect.stack()[depth][0]
        names = [k for k,v in frame.f_locals.items() if v == obj]
    return names


def dictof(obj, deep = True):
    if hasattr(obj, '__dict__'): d = obj.__dict__
    else: d = {attr:getattr(obj,attr) for attr in dir(obj)}
    return d if deep else visible(d)

def introspect(obj, deep = True, name = None):
    # If we didn't specify a name, guess.
    # Guessing the name is okay, because this function is "final." i.e.,
    # no other functions rely on its results. It's just for debugging.
    if not name: name = visible(obj2names(obj))[0]
    objdict = dictof(obj) if deep else visible(dictof(obj))
    for key,val in objdict.items():
        print("{name}[{key}]: {val}".format(**locals()))

def getbases(cls):
    """Returns a list of all the base classes of a class"""
    bases = list(cls.__bases__)
    for base in bases:
        bases += [b for b in getbases(base) if b not in bases]
    return bases

#################################
### GENERAL UTILITY FUNCTIONS ###
#################################

def shell(cmd):
    """Like os.system, but returns cmd's output as a string"""
    pipe = os.popen(cmd)
    return pipe.read()

def grep(pattern, lines, *opts):
    """
    The *opts should be passed in as raw re.search options. For example:
    re.I performs case-insensitive search (like grep -i),
    re.S performs a dot-all search (like pcregrep -M), etc.
    If "lines" is a '/list|string/', this returns a '&'
    """
    if   isinstance(lines, list):
        return [l for l in lines if re.search(pattern, l, *opts)]
    elif isinstance(lines, str):
        return '\n'.join(grep(pattern, lines.split('\n')))
    else: raise TypeError("I don't know how to grep this.")

def group(iterable, key):
    """Forget itertools.groupby. This is much better."""
    d = {}
    for item in iterable: d.setdefault(key(item), []).append(item)
    return d

def mingroup(iterable, key):
    groups = group(iterable, key)
    minkey = min(groups.keys())
    return groups[minkey]

def zeropad(n, N):
    """Pad n with zeros until result has same number of digits as N"""
    return str(n).zfill(1 + math.floor(math.log10(N)))

def rotate(pairs):
    return list(zip(*pairs))

coin = lambda p = 0.5:  np.random.binomial(1, p)
dice = lambda n = 9:    random.randint(0, n)


################################
### DYNAMIC OBJECT UPGRADING ###
################################

# Some classes and functions that do (in bits and pieces)
# what I tried to do all at once with libnode.
# In practice, these small composable units are usually
# a better solution to the problem than libnode is/was.
# Also, these require no structure on the objects,
# not even ordinal structure, so we can use these
# helper functions on (say) lists of functions,
# which is *very* helpful in combination with the
# embryology analysis.

class listy(list):
    @property
    def pairs(self):
        return type(self)(zip(self[:-1], self[1:]))

    @property
    def inner(self):
        return self[1:-1]

    @property
    def min(self):
        """
        Note, this is the far left element, not necessarily the "minimum"
        w.r.t. some ordinal structure, because listy doesn't require its 
        elements to have ordinal structure. Use libnode for that.
        """
        return self[0]

    @property
    def max(self):
        """Same deal as above"""
        return self[-1]

def linked(objs, Null = None):
    """
    Turn an iterable into a linked list by setting "left" and "right" 
    attributes on its elements. Note: To keep this function as and
    predictable as possible, we don't try to automatically upgrade the
    elements if they're immutable. If you need to do this, just type
    linked(upgradeitems(objs)), or to do it all at once while also
    upgrading the container itself, use upgradeall(objs).
    """
    if not objs:
        return objs
    for l, r in zip(objs[:-1],objs[1:]):
        l.right = r
        r.left  = l
    objs[0].left    = Null
    objs[-1].right  = Null
    return objs

def classy(obj):
    """Make a *new subclass* of obj's class, so we can customize it"""
    base = type(obj)
    name = "classy%s" % base.__name__
    cls  = type(name, (base,), {})
    return cls

def upgrade(obj):
    """
    Turns an instance of some class "blah" into an instance of a
    customizable subclass of blah. e.g., turn a string into an
    equivalent customizable string. If obj is an instance of some
    class with a big hairy __init__ function, this isn't what you want.
    Generally this is helpful for upgrading instances of built-in types
    dynamically, without having to make a new top-level subclass.
    """
    cls = classy(obj)
    return cls(obj)

def upgradeitems(objs):
    """
    Apply "upgrade" to all the elements of an iterable.
    Note: all the elements should be of the same type.
    This isn't required, but it lets us create only one
    class instead of N, which would be fairly ridiculous.
    """
    if not objs: return objs
    cls  = classy(objs[0])
    return type(objs)(map(cls, objs))

def upgradeall(objs, Null = None):
    """
    Upgrades both an iterable and its items. Example:
    =================================================
    import string
    letters = list(string.ascii_lowercase)
    ll = upgradeall(letters, Null = '!')
    for l in ll:
        print(l.left, l, l.right)
    print(ll.inner)
    print(ll.pairs)
    print(ll.min, ll.max)
    """
    good_items       = upgradeitems(objs)
    better_items     = linked(good_items, Null)
    better_container = listy(better_items)
    return better_container

# This acts a bit weird when used from other modules. Not sure why.
clsfmt = """
class classy{0}({0}):
    @property
    def pairs(self):
        return type(self)(zip(self[:-1], self[1:]))

    @property
    def inner(self):
        return self[1:-1]
"""

def improve(iterable):
    """
    How it works
    ============
    l = [0,1,2,3,4]
    t = (2,3,4,5,6)
    s = {5,4,7,8,6}
    r = range(0,10,2)
    g = (x**2 for x in {5,4,7,8,6})
    L,T,S,R,G = [improve(X) for X in (l,t,s,r,g)]
    _=[print(X)       for X in (L,T,S,R,G)]
    _=[print(type(X)) for X in (L,T,S,R,G)]
    _=[print(X.inner) for X in (L,T,S,R,G)]
    _=[print(X.pairs) for X in (L,T,S,R,G)]
    """
    try:
        iterable[0] # fail on purpose if we can't index
        base = type(iterable).__name__
        namespace  = {}
        exec(clsfmt.format(base), namespace)
        cls = namespace["classy%s" % base]
        return cls(iterable)
    except TypeError:
        return improve(list(iterable))

########################################
### SYNTAX HACKS AND METAPROGRAMMING ###
########################################

def autodescriptors(cls):
    """New syntax for making classmethods, staticmethods, & properties"""
    flags = dict(pr_ = property, cm_ = classmethod, sm_ = staticmethod)
    for flag, descriptor in flags.items():
        attrs = {k:v for k,v in vars(cls).items() if k.startswith(flag)}
        for k,v in attrs.items():
            setattr(cls, k[len(flag):], descriptor(v))
            delattr(cls, k)
    return cls

# Better way to implement macros, compared to badideas.Macro.
# However, this implementation makes it hard (impossible?) to use 
# them at the top level. i.e., we can use macros.func to get the
# current function name, but we can't as easily type something like 
# __func__ = macros.func and have __func__ do the same thing.
# This is true because descriptors are attributes of a class that 
# execute their __get__ (or __set__, etc.) code when we fetch them 
# *through* an instance. However, the uglier implementation in
# badideas.py still gives us a proper implementation of __func__.
class macro:
    """A descriptor defining a macro-like object"""
    def __init__(self, cmd): self.cmd = cmd
    def __get__(self, obj, type = None): return eval(self.cmd)

class macros:
    """Macros have to be class attributes for this hack to work"""
    cow    = macro("os.system('cowsay Gotcha bitch!')")
    func   = macro("__import__('traceback').extract_stack()[-3][2]")
    func0  = macro("__import__('traceback').extract_stack()[-3][2]")
    func1  = macro("__import__('traceback').extract_stack()[-4][2]")


#####################################
### DEBUGGING AND PRETTY PRINTING ###
#####################################

colors = Namespace(
    black   =   '\033[01;30m',
    red     =   '\033[01;31m',
    green   =   '\033[01;32m',
    yellow  =   '\033[01;33m',
    blue    =   '\033[01;34m',
    purple  =   '\033[01;35m',
    cyan    =   '\033[01;36m',
    gray    =   '\033[01;37m',
    grey    =   '\033[01;37m',
    white   =   '\033[01;39m',
    end     =   '\033[00m',
)

def colorize(msg, color = 'white'):
    return "{0}{1}{2}".format(getattr(colors, color), msg, colors.end)

def debug(msg, showfunc = True):
    prefix = "{0.blue}[{0.white}*{0.blue}]{0.white} ".format(colors)
    prefix += "{0.func1}: ".format(macros) if (showfunc) else ""
    prefix += "{0.end}".format(colors)
    print("{0}{1}".format(prefix, msg))

def banner(msg, char = '*', textcolor = 'white', bannercolor = 'blue'):
    length  = len(msg) + 8
    line    = colorize(char*length, bannercolor)
    side    = colorize(char*3,      bannercolor)
    newmsg  = colorize(msg,         textcolor)
    print("{0}\n{1} {2} {1}\n{0}".format(line, side, newmsg))


#######################
### FUZZY REASONING ###
#######################

import editdistance

class fuzzy:
    """Simple helper functions for dealing with fuzzy comparison"""

    def __init__(self): raise TypeError("I'm a library, yo.")

    @classmethod
    def dist(cls, w1, w2):
        return editdistance.eval(w1, w2)

    @classmethod
    def dists(cls, word, wordlist):
        return {w:cls.dist(word, w) for w in wordlist}

    @classmethod
    def mostlike(cls, word, wordlist, cutoff = None):
        dists   = cls.dists(word, wordlist)
        if not isinstance(cutoff, int): cutoff = min(dists.values())
        bests   = [w for w in dists if dists[w] <= cutoff]
        return bests


##################################
### GET READY TO DO THE IMPORT ###
##################################

### TESTS, TO BE RUN ON IMPORT ###
def __test():
    assert(obj2names(obj2names) == ['obj2names'])
    assert(fuzzy.dist('dick', 'duck') == 1)
    assert(fuzzy.dist('fuck', 'fork') == 2)
    dists = fuzzy.dists('aa',['ab','aaa','a'])
    assert(all([x == 1 for x in dists.values()]))
# Crash if any assumptions are violated
__test()
del __test

