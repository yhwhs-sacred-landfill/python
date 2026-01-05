#!/usr/bin/env python3

__all__ = ['colors', 'log', 'log2', 'die', 'makelogger']

from meta import DictlikeClass

class colors(metaclass = DictlikeClass):

    black  = "\033[01;30m"
    red    = "\033[01;31m"
    green  = "\033[01;32m"
    yellow = "\033[01;33m"
    blue   = "\033[01;34m"
    purple = "\033[01;35m"
    cyan   = "\033[01;36m"
    gray   = "\033[01;37m"
    white  = "\033[01;39m"

    light_black  = "\033[00;30m"
    light_red    = "\033[00;31m"
    light_green  = "\033[00;32m"
    light_yellow = "\033[00;33m"
    light_blue   = "\033[00;34m"
    light_purple = "\033[00;35m"
    light_cyan   = "\033[00;36m"
    light_gray   = "\033[00;37m"
    light_white  = "\033[00;39m"

    end = "\033[00m"


def makelogger(prefix       = '',
               prefix_color = 'blue',
               text_color   = 'White',
               exit_after   = False):

    TXT = colors[text_color]
    PRE = colors[prefix_color]
    END = colors.end

    def logger(*args, **kwargs):

        print("{0}{1}{2}".format(PRE, prefix, TXT), *args, END, sep = '')

        if (exit_after):
            import sys
            sys.exit(1)

    return logger

log = makelogger(
    prefix = '{c.blue}[{c.white}*{c.blue}] '.format(c = colors), 
    text_color = 'white'
)

log2 = makelogger(
    prefix = '  -> ',
    prefix_color = 'yellow',
    text_color = 'white'
)

die = makelogger(
    prefix = 'ERROR: ',
    prefix_color = 'red',
    text_color = 'white',
    exit_after = True
)
