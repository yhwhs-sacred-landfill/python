#!/usr/bin/python3

# Clever hack: How to use 'self' in functions
wait = lambda: __import__("time").sleep(0.01)

def getself():
    import traceback
    selfname = traceback.extract_stack()[-2][2]
    self = [v for k,v in globals().items() if k == selfname][0]
    return self

def circlejerk(x = 'boring'):
    self = getself()
    wait()
    self.count = (self.count + 1) if (hasattr(self,'count')) else 0
    print("count: {0:03d}, x: {1}".format(self.count, x))
    level = self.count
    dict(boring = lambda: self('secret') if (self.count<300) else 0,
         secret = lambda: self('hooray'),
         hooray = lambda: self('boring'),
    )[x]()
    print("back down stack: {0:03d}".format(level))
    wait()
    return level

circlejerk()


