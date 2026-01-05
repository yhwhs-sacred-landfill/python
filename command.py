#!/usr/bin/python3

import os, sys, re, glob, cmd

c = cmd.Cmd()

c.do_foo  = lambda txt:   print("You typed: %s" % txt)
c.do_wget = lambda url: os.system("wget %s" % url)

c.cmdloop()


