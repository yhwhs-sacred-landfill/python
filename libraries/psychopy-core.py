#!/usr/bin/env python2

import os
import psychopy.core

def sl():
    print ""

# Introduction
sl()
print "Hi! We'll be going over some functions in the python library called psychopy. I'll try not to go too fast. I'll stop a lot so you can catch up. Whenever you're ready to go to the next step, press any key."
raw_input()

# getTime()
print "The time since we began is:"
print "psychopy.core.getTime() == ", psychopy.core.getTime()
raw_input()

# getAbsTime()
print "The time since January 1st, 1970 is:"
print "psychopy.core.getAbsTime() == ", psychopy.core.getAbsTime()
raw_input()

# psychopy.core.wait(secs, hogCPUperiod)
print \
"The function psychopy.core.wait(secs, hogCPUperiod) waits for 'secs' seconds.\n"+\
"It uses an imprecise method until only 'hogCPUperiod' many seconds are left.\n"+\
"Then it becomes CPU intensive but more accurate by polling the clock constantly.\n"+\
"Let's call this function.\n"
secs = raw_input("How many seconds do you want to wait?: ")
if secs == "":
    secs = '30'
    print "Hey derpy, I asked you a question.\n" +\
    "I'll set secs = " + secs + " since you weren't listening.\n"
else:
    print "Alright, we'll set secs = " + secs + "\n"

hogCPUperiod = raw_input("What about hogCPUperiod? " + \
               "A good default is 0.2, but any number works: ")
if hogCPUperiod == "":
    print "Goddammit, why can't you listen???\n" +\
    "I'll set hogCPUperiod = " + secs + " to punish you.\n" +\
    "It's the largest I can make it.\n"
    hogCPUperiod = secs
else:
    print "Alright, we'll set hogCPUperiod = " + hogCPUperiod + "\n"

raw_input("Press a key when you're ready to do some serious waiting...")

print "\nCalled psychopy.core.wait(secs=" + secs + ", " + \
                              "hogCPUperiod=" + hogCPUperiod + "). Now waiting..." 
psychopy.core.wait(secs=float(secs), hogCPUperiod=float(hogCPUperiod))
raw_input("\nDone waiting. Press a key to continue.")

# psychopy.core.Clock()
print "\nThe class psychopy.core.Clock lets us keep track of time."
raw_input("Press a key to define one.")
print "\nmyclock = psychopy.core.Clock()\n"; myclock = psychopy.core.Clock()
raw_input("Clock defined. Now let's add time to our clock, and have it count down.")
print "\nWe'll execute this code:\n\nmyclock.reset()\nmyclock.add(5)\n"
raw_input("I'll explain why when you press a key...")
print "\nThe myclock.reset() part is necessary because you just defined the clock, but we're still here yammering away, and the clock is already ticking. So we need to reset the clock before we begin.\n"
print "After we reset the clock, typing myclock.add(5) will add five seconds to it."
raw_input()
print "Then we'll execute this code..."
print \
"""
while myclock.getTime() < 0:
    print "Boop"
    psychopy.core.wait(secs=1, hogCPUperiod=0.1)
print "Done waiting!"
"""
print "That will say 'Boop' once per second until our clock runs out."
print "Then it will announce when we're done waiting.\n"
raw_input("Ready to reset the clock, add time, and start the boops?\n")
raw_input("Sorry, I can't hear you when you press the key like a pussy...\n" + \
           "Press it like you mean it!\n")
myclock.reset()
myclock.add(5)
while myclock.getTime() < 0:
    print "Boop"
    psychopy.core.wait(secs=1, hogCPUperiod=0.1)
print "Done waiting!\n"

os.system("""
cowsay << _EOF_
Alright, we're all done here!\n\n
Press any key to say goodbye.
_EOF_
""")
raw_input()
