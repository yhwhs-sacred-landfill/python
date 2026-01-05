#!/usr/bin/python3

# class u5678
class 噸:

    chingchongs = 0

    def __init__(self, firstname = "Ching", lastname = "Chong"):
        self.firstname  = firstname
        self.lastname   = lastname
        self.__class__.chingchongs += 1
        print("New ching-chong created! Total is %s" 
              % self.chingchongs)

# u8989 = u5678(firstname = u8888, lastname = u9999)
覉 = 噸(firstname = '袈', lastname = '香')
print("First name = %s" % 覉.firstname)
print("Last  name = %s" % 覉.lastname)

print()

# u8787 = u5678(firstname = u7777, lastname = u6666)
螇 = 噸(firstname = '睷', lastname = '晦')
print("First name = %s" % 螇.firstname)
print("Last  name = %s" % 螇.lastname)
