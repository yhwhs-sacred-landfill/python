#!/usr/bin/env python2

# Object oriented programming!!!

# INDEX:
# (1) BASICS
# (2) CONSTRUCTORS: THE __init__ METHOD
# (3) TOSTRING: THE __str__ METHOD
# (4) PRIVATE ATTRIBUTES AND METHODS
# (5) CLASS ATTRIBUTES AND STATIC METHODS
# (6) THROWING IT ALL TOGETHER



# (1) BASICS
class Critter(object):
    """ A virtual pet """

    # Defining a method!
    def talk(self):
        print "Hi. I'm an instance of class Critter."

crit = Critter()
crit.talk()


# (2) CONSTRUCTORS: THE __init__ METHOD

class Critter(object):

    # "Initialization method"
    def __init__(self,name): # self is a special parameter. # name is an attribute
        print "A new critter has been created!"
        self.name = name    
    
    # Defining a method!
    def talk(self):
        print "\nHi. I'm an instance of class Critter.\n"

crit1 = Critter("Jason")
crit1.talk()

crit2 = Critter("Erin")
crit2.talk()

print crit1
print crit1.name


# (3) TOSTRING: THE __str__ METHOD
class Critter(object):
    
    def __init__(self,name):
        print "A new critter has been created!"
        self.name = name    
        
    # When you have a constructor, also create a toString. This is also a method.
    def __str__(self):
        rep = "Critter object\n"
        rep += "name: " + self.name + "\n"
        return rep
    
    # Defining a method!
    def talk(self): # Talk is the name of the method. 
        print "\nHi. I'm an instance of class Critter.\n"

# These are instances of the class Critter. This is like "Cat."
crit1 = Critter("Jason")
crit1.talk()

crit2 = Critter("Erin")
crit2.talk()

print crit1
print crit1.name


# (4) PRIVATE ATTRIBUTES AND METHODS
class Critter(object):
    """ A virtual pet """

    def __init__(self, name, mood):
        print "A new critter has been created!"
        self.name = name    # Public method
        self.__mood = mood  # Private method

    def talk(self):
        print "\nI'm", self.name
        print "Right now I feel", self.__mood, "\n"

    def __private_method(self):
        print "This is a private method."
        
    def public_method(self):
        print "This is a public method"
        self.__private_method()
                        
crit = Critter(name = "Dan", mood = "Happy")
# print crit.mood                       # Doesn't work
# print crit.__mood                     # Also doesn't work
print crit._Critter__mood               # This works
# print crit.private_method()           # Doesn't work
# print crit.__private_method()         # Also doesn't work
print crit._Critter__private_method()   # This works
print crit.public_method()              # This works too


# (5) CLASS ATTRIBUTES AND STATIC METHODS

class Critter(object):
    """ A virtual pet """
    total = 0 # Creating a class attribute. Features of the set, not elements.
    
    def status(): 
        print "\nThe total number of critters is:", Critter.total
        
    # Static method
    status = staticmethod(status)
    
    # Initialization method
    def __init__(self,name): #self is a special parameter. #name is an attribute
        print "A new critter has been created!"
        self.name = name
        Critter.total += 1

print "\nThe total number of critters is:", Critter.total

crit1 = Critter("Critter 1")
crit2 = Critter("Critter 2")
crit3 = Critter("Critter 3")
crit4 = Critter("Critter 4")

Critter.status()

print "\nAccessing the class attribute through an object:"
print "\nThe total number of critters is:", crit1.total


# (6) THROWING IT ALL TOGETHER

class Critter(object):
    """ A virtual pet """
    def __init__(self, name, hunger = 0, boredom = 0):
        self.name = name 
        self.hunger = hunger
        self.boredom = boredom
    
    def __pass_time(self):
        self.hunger += 1
        self.boredom += 1
    
    def __get_mood(self):
        unhappy = self.hunger + self.boredom
        if unhappy < 8:
            mood = "happy"
        elif 8 <= unhappy < 16:
            mood = "decent"
        elif 16 <= unhappy < 24:
            mood = "frustrated"
        else:
            mood = "mad as hell"
        return mood
    
    mood = property(__get_mood)
    
    def talk(self):
        print "I'm", self.name, "and I feel", self.mood, "now.\n"
        self.__pass_time()
        
    def eat(self, food = 5):
        print "Good. Thank you."
        self.hunger -= food
        if self.hunger < 0:
            self.hunger = 0
        self.__pass_time()
        
    def play(self, fun = 5):
        print "Yeaaaaah!"
        self.boredom -= fun
        if self.boredom < 0:
            self.boredom = 0
        self.__pass_time()
    
def main():
    crit_name = raw_input("What do you want to name your critter?\n")
    crit = Critter(crit_name)
    
    choice = None
    while choice != "0":
        print \
                """
                Critter Caretaker
                
                0 - Quit
                1 - Listen to Critter
                2 - Feed your Critter
                3 - Play with your Critter
                """
        choice = raw_input("Choice: ")
        print
        
        if choice == "0":
            print "Goodbye"
        elif choice == "1":
            crit.talk()
        elif choice == "2":
            crit.eat()
        elif choice == "3":
            crit.play()
        else:
            print "\nSorry, that is not what I asked for."

main()
