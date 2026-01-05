#!/usr/bin/env python2

def ask_yes_no(question):
    """ Asks a yes no question """
    response = None
    while response not in ("y", "n"):
        response = raw_input(question).lower()
    return response

answer = ask_yes_no("\nPlease enter 'y' or 'n': ")

if answer.lower() == "y":
    answer_full = "Yes"
elif answer.lower() == "n":
    answer_full = "No"
else:
    answer_full = "to visit the dumpster"
    print("Try again, moron.")

print("I think you meant \'", answer_full, "\', you lazy buffoon.")

raw_input("\n\nPress the enter key to exit.")

###############################################

def birthday(name = "Blayson", age = 50):
    print("Happy birthday,", name, "!", "\n", "I hear you are", age, "today.\n\n")
birthday()
birthday(age = 22)
birthday(name = "Jason")
birthday(name = "Jason", age = "26")

###############################################

def instructions():
    """ Displays the game instructions """
    print("""
            Alrighty, here are the instructions.
            You will make a move by entering a number from 1 to 9.
            The number will correspond to the obvious square in the board.
            That's it.
            """)
#Program begins here

print('Welcome to the tic-tac-toe game. Type "instructions" for help.'

term = raw_input("What would you like to do?\n")

if term.lower() == "instructions":
    instructions()
    raw_input("Press the enter key to exit.")
    print("You probably understand how to play now")
