#!/usr/bin/python3

import os, sys, string

class Pipey:

    def __init__(self, cmd):
        self.done = False
        self.msg  = ''
        self.cache = [None]*10
        self.pipe = os.popen(cmd)
        self.char = None
        self.start_strings = ['\n< ', '\n/ ']
        self.stop_strings  = [' >\n', ' /\n']
        self.which = None

        while not self.justSawAny(self.start_strings):
            self.char = self.next()
            if self.char == None: 
                sys.exit("No message found")

        while not self.justSawAny(self.stop_strings):
            self.msg += self.char
            self.char = self.next()

        self.msg = self.msg.strip(self.which)

    def next(self):
        char = self.pipe.read(1)
        if len(char) == 0:
            self.done = True
            return None
        elif len(char) > 1:
            raise Exception("What the fuck?")
        self.cache = [char] + self.cache[:-1]
        return char

    def justSaw(self, chars):
        n = len(chars)
        #print(self.cache)
        #print(self.cache[1:n+1])
        #print(self.cache[1:n+1][::-1])
        return (self.cache[1:n+1][::-1] == list(chars))

    def justSawAny(self, stringlist):
        just_saw_list = [s for s in stringlist if self.justSaw(s)]
        if len(just_saw_list) > 0:
            self.which = just_saw_list[0]
        return (just_saw_list != [])

pipe = Pipey('cowsay bam bitches')
print(pipe.msg)

pipe = Pipey('cowsay yo mama so fat she be like god damn that bitch fucking fat as fuck')
print(pipe.msg)

