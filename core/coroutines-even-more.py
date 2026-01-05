#!/usr/bin/python3

import time

class Config:
    def __init__(self, cogen = None, name = '', i = 0, parent = False):
        self.parent = parent
        self.cogen  = cogen
        self.name   = name
        self.i      = i

    @property
    def buddy(self):
        return self.cogen

def gen(config):
    print("Step 1: %s" % config.name)
    x = yield None
    print("Step 2: %s" % config.name)
    while True:
        time.sleep(0.05)
        if config.parent:
            x = config.buddy.send(config.i)
        else:
            x = yield config.i
        print("%s got %s" % (config.name, x))
        config.i += 1

f_conf = Config(name = 'f', i = 0, parent = True)
g_conf = Config(name = 'g', i = 1000)
f = gen(f_conf); next(f)
g = gen(g_conf); next(g)

f_conf.cogen = g
g_conf.cogen = f

# Uncomment this to test the above example
#next(f)


##################################################
### ANOTHER ATTEMPT. WORKS BETTER IN SOME WAYS ###
##################################################

def gen2(config, i = 0, name = ''):
    x = yield None
    while True:
        time.sleep(0.05)
        x = yield i
        print("%s got %s" % (name, x))
        i += 1

f = gen2(f_conf, name = 'f', i = 0)
g = gen2(g_conf, name = 'g', i = 1000)

ret = next(g)
while True:
    for you in [f,g]:
        ret = you.send(ret)
