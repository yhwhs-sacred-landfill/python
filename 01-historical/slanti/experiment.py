#!/usr/bin/python2


def getFilename(perm):
    import time
    date = "-".join(time.ctime().split()[1:4])
    return "experiment-{0}-{1}.log".format(perm, date)


consentForm = """
Welcome to the experiment!
The experiment will last approximately N minutes. 
If you finish early, please sit quietly until you are dismissed.
If for any reason you are unable to complete the experiment, 
you will receive full credit for your participation.

Press enter to begin.
"""

raw_input(consentForm)

name = raw_input("Enter your name: ")
while name == "":
    print("Sorry, I need your name before we can proceed.\n")
    name = raw_input("Enter your name: ")

perm = raw_input("Enter the last 4 digits of your perm: ")
age  = raw_input("Enter your age: ")
sex  = raw_input("Enter your sex: ")


filename = getFilename(perm)
logfile = open(filename, "a")
logfile.write("Name = " + name + "\n")
logfile.write("Age  = " + age + "\n")
logfile.write("Sex  = " + sex + "\n")
logfile.close()
