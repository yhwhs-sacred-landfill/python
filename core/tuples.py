#How to use tuples

#Create a tuple
inventory = ()

if not inventory:
    print "You ain\'t got nothin\', biatch!"
    raw_input("\nPress the enter key to continue.\n")

#Add stuff to the inventory
inventory = ("apples",
             "blueberries",
             "Yo mama",
             "Yoyo Ma",
             "Cake")

print "The inventory is:\n", inventory

print "Your items are:"
for item in inventory:
    print item

raw_input("\nPress the enter key to continue.\n")
