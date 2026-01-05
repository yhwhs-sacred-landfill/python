#!/usr/bin/python3

class ContextManager:

    num = 0
    @classmethod
    def register(cls, self):
        cls.num += 1
        self.num = cls.num

    @classmethod
    def destroy(cls):
        cls.num -= 1

    @classmethod
    def withdo(cls):
        with cls() as c:
            c.dostuffs()

    def __init__(self):
        self.num += 1
        self.register(self)

    def __enter__(self):
        print("In __enter__ for instance number %s" % self.num)
        return self # Without this, self becomes None and it explodes

    def __exit__(self, type, value, traceback):
        print("In __exit__  for instance number %s" % self.num)
        self.destroy()

    def dostuffs(self):
        print("In dostuffs  for instance number %s" % self.num)


with ContextManager() as c, ContextManager() as d, ContextManager() as e:
    c.dostuffs()
    d.dostuffs()
    e.dostuffs()

print("\nNow: A with statement inside an alternate constructor")
ContextManager.withdo()
