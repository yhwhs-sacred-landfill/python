#!/usr/bin/python3

import shlex
import subprocess


class unix:

    """ A unix shell monad """

    def __init__(self, text = ""):
        # Conceptually this is just "self.text = text", but with an
        # extra bit to ensure idempotence and make us monadic(-ish)
        self.text = text if not isinstance(text, self.__class__) \
                         else text.text

    def __getattribute__(self, name):
        try:    return super().__getattribute__(name)
        except: return self.__getattribute_as_unix_cmd__(name)

    def __getattribute_as_unix_cmd__(self, name):
        """ the only method that really matters """
        def cmd(arg = ""):
            process = subprocess.Popen([name] + shlex.split(arg), \
                      stdin = subprocess.PIPE, \
                      stdout = subprocess.PIPE)
            self_as_text = self.text.encode()
            process.stdin.write(self_as_text)
            process.stdin.close()
            output_as_text = process.stdout.read().decode()
            output_as_unix = self.__class__(output_as_text)
            return output_as_unix # be monad-y :P
        return cmd

    def __repr__(self):
        return self.text



# A more sane alias for the main class, if we feel like being sane:
Text = unix

# These functions aren't necessary at all,
# but if we feel like making the first call of each pipeline
# look a bit nicer, we can just define little functions to act as
# our aliases, and then use 'from unix import *' instead of
# just 'import unix'
def echo(arg):
    return unix().echo(arg)

def cat(arg):
    return unix().cat(arg)

def find(arg):
    return unix().find(arg)

def locate(arg):
    return unix().locate(arg)


# Okay, now head over to the examples file...
