# Global variables and constants

def read_global():
    print "From the inside of the local scope of read_global(), the value is:", value
    
def shadow_global():
    value = 10541
    print "From the inside of the local scope of shadow_global(), the value is:", value
    
def change_global():
    global value
    value = 910841
    print "From the inside of the local scope of change_global(), the value is:", value
    
# Main
value = 666
print "In the global scope, value has been set to:", value, "\n"

read_global()
print "Back in the global scope, the value is still:", value, "\n"

shadow_global()
print "Back in the global scope, the value is still:", value, "\n"

change_global()
print "Back in the global scope, the value has been changed to:", value, "\n"

raw_input("\n\nIronically, press the enter key to exit.")

##################################

# Another example

def scope_test():
    def do_local():
        spam = "local spam"
    def do_global():
        global spam
        spam = "global spam"

    spam = "test spam"
    do_local()
    print "After local assignment:", spam
    do_global()
    print "After global assignment:", spam

scope_test()
print "In global scope:", spam
