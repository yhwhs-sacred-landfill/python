username = ''
password = ''
password_repeat = ''
while not username:
    username = raw_input("Username: ")
while not password:
    password = raw_input("Password: ")
while not password_repeat:
    password_repeat = raw_input("Please enter your password again: ")

if password == password_repeat:
    print "\nGood job!"
else:
    print "You fucked up..."

raw_input("Press enter to exit")