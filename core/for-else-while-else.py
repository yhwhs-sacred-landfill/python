#!/usr/bin/python3

# The else suite is executed after the for or while, 
# but only if the loop terminates normally (not by a break).

print("EXAMPLE 1: THE ELSE CONDITION EXECUTES IN A FOR LOOP")
for i in range(10):
    print(i)
else:
    print("In else block of for loop\n")


print("EXAMPLE 2: THE ELSE CONDITION DOES NOT EXECUTE IN A FOR LOOP")
for i in range(10):
    if i == 7: print("Warning: i is 7. Breaking out!\n"); break
    else:      print(i)
else:
    print("This should never execute!\n")


print("EXAMPLE 3: THE ELSE CONDITION EXECUTES IN A WHILE LOOP")
i = 0
while i < 10:
    print(i)
    i += 1
else:
    print("In else block of for loop\n")


print("EXAMPLE 4: THE ELSE CONDITION DOES NOT EXECUTE IN A WHILE LOOP")
i = 0
while i < 10:
    if i == 7: print("Warning: i is 7. Breaking out!\n"); break
    else:      print(i); i += 1
else:
    print("This should never execute!\n")
