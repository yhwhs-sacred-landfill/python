#!/usr/bin/python3

# How python turns tabs into spaces
# Note: Remember to highlight tabs when experimenting with these rules.
# Note: TabError and IndentationError cannot be caught as exceptions.

# This raises an IndentationError
def mixed_tabs_and_spaces_one():
	print("Tabs are replaced (from left to right) by one to")
	print("eight spaces such that the total number of characters")
	print("up to and including the replacement is a multiple of eight")
    print("(this is intended to be the same rule as used by Unix).")
	print("The total number of spaces preceding the first non-blank")
	print("character then determines the line's indentation.")

# This raises a TabError. Not IndentationError, b/c the indentation is
# consistent (since python replaces tabs with the smallest number such
# that the total running replacement is divisible by eight). However,
# since we mix tabs and spaces in a way that makes the indentation level
# depend on the width of a tab expressed in spaces, we get a TabError.

def mixed_tabs_and_spaces_two():
	print("Tabs are replaced (from left to right) by one to")
	print("eight spaces such that the total number of characters")
	print("up to and including the replacement is a multiple of eight")
        print("(this is intended to be the same rule as used by Unix).")
	print("The total number of spaces preceding the first non-blank")
	print("character then determines the line's indentation.")


# This actually works, due to the \t -> ~8 rule above
def mixed_tabs_and_spaces_three():
	if True:
            print("Fuck")
mixed_tabs_and_spaces_three()


# This doesn't work, since we mix a single tab with eight spaces
def mixed_tabs_and_spaces_four():
	if True:
        print("Fuck")


# This *does* work, since we mix a single tab with *nine* spaces
def mixed_tabs_and_spaces_five():
	if True:
         print("Fuck")
mixed_tabs_and_spaces_five()


# This gives a TabError 
def mixed_tabs_and_spaces_six():
    if True:
	print("Fuck")


# Even this gives a TabError
def mixed_tabs_and_spaces_seven():
    if True:
	   print("Fuck")


# This actually works, though
def mixed_tabs_and_spaces_eight():
    if True:
	    print("Fuck")
mixed_tabs_and_spaces_eight()


# Even *this* gives a TabError!
def mixed_tabs_and_spaces_nine():
    if True:
		print("Fuck")


# Let's figure this out...
# Presumably, the algorithm python uses to determine whether we have 
# "mix(ed) tabs and spaces in a way that makes the indentation level
# depend on the width of a tab expressed in spaces" doesn't allow for 
# the possibility that "the width of a tab expressed in spaces" is zero.
# So it should be the case that:
# (1) We can mix tabs and spaces *across* indentation levels, as long as
#     we have valid indentation when replacing *all* tabs with a 
#     single space, as in mixed_tabs_and_spaces_ten() below.
# (2) We cannot mix tabs and spaces *within* an indentation level, since
#     doing so will always make the precise indentation level depend on
#     the number of spaces each tabs is translated into. The one
#     exception to this is when the exact same pattern of tabs and
#     spaces is used within a given indentation level, as in the function
#     mixed_tabs_and_spaces_twelve() below.

def mixed_tabs_and_spaces_ten():
 if True:
		print("Fuck")
mixed_tabs_and_spaces_ten()


def mixed_tabs_and_spaces_eleven():
 if True:
	 if True:
			print("Fuck")
			print("Cake")
mixed_tabs_and_spaces_eleven()


# As expected we can mix tabs and spaces *between* indentation levels
# when this is unambiguous, and we can mix tabs and spaces *within* an
# indentation level only when we use the exact same pattern of tabs and
# spaces everywhere inside that indentation level (since that's the only
# way we can make that particular indentation level unambiguous.)
def mixed_tabs_and_spaces_twelve():
 if True:
	 if True:
	 	print("Fuck")
	 	print("Cake")
mixed_tabs_and_spaces_twelve()


def only_spaces_but_weird():
    if True:
       if True:
         if True:
          print("Well, I guess this works!")

only_spaces_but_weird()
