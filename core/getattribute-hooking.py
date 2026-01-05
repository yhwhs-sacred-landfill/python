#!/usr/bin/python3

class Smart:

    def __getattribute__(self, attr):
        try:
            return object.__getattribute__(self, attr)
        except:
            return 69

s = Smart()
s.name = 'fuckface'
print(s.name)
print(s.x)


