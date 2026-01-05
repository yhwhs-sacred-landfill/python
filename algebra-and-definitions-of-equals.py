#!/usr/bin/env python3

"""
    What on earth is algebra?

    I don't actually know.

    Let's do something different.
"""

from dataclasses import dataclass

@dataclass
class Person:
    name    : str
    age     : int
    address : str

    def __eq__(self, other):
        """ This is where we get to define what "equals" means. """
        if (self.name == other.name):
            return True
        else:
            return False

person1 = Person(name='Bob', age=21, address='New York')
person2 = Person(name='Bob', age=42, address='The Moon')

print('Is person1 equal to person2? ->', person1 == person2)
# Yes, according to this definition, all Bobs are equal.
# This definition of "equals" just looks at someone's name.

# =====================================================================
# Isn't this a silly definition? The "equals" in math can't be as dumb
# as an "equals" for people that thinks all Bobs are the same guy.
# =====================================================================

@dataclass
class TextbookNumber:

    expression : str

    def __eq__(self, other):
        """ This is where we get to define what "equals" means. """
        if (eval(self.expression) == eval(other.expression)):
            return True
        else:
            return False

number1 = TextbookNumber('8')
number2 = TextbookNumber('7 + 1')
number3 = TextbookNumber('2 * 2 * 2')

print('Is number1 equal to number2? ->', number1 == number2)
print('Is number2 equal to number3? ->', number2 == number3)
print('Is number3 equal to number1? ->', number3 == number1)

# This is like the "equals" that couldn't tell the difference between Bobs.

# According to this definition, all eights are the same person.

# =================================================================
# Moral of the story: Every definition of "equals" is *incomplete*.
# Any concept of "equals" has to ignore some facts about a thing
# and focus on others.
# =================================================================

# Okay but isn't this a silly point to make?

# Why would we want our "eights" to know whether they were born from:

# 7 + something             (where "something" happens to be 1)
#
# 2 * stuff                 (where "stuff" happens to be 4)
# 
# thing * thing * thing     (where "thing" happens to be 2)


# I mean come on, numbers are numbers.

# ============================================
# Machine Learning and Artificial Intelligence
# ============================================

# If you go find some of the fanciest nerdiest highest paid folks
# working at places like Apple and Google and Facebook and Amazon
# on the latest and most advanced methods of making machines smart
# (basically folks who get paid to build robot brains with math)
# you'll find their entire job is based on this funny version of
# equals that cares how their "eights" were born.
#
# For them:
#
# 7 + something  (where "something" happens to be 1)
#
# is totally different from
#
# 2 * stuff      (where "stuff" happens to be 4)
#
#
# Why would you care how your eights were born?
# 
# Because when you do some behavior in the real world,
# just seeing the result of your behavior is pointless.
#
# If you go into the kitchen on Wednesday and put your hand on a hot stove,
# get badly burned, and then as a result, you learn to avoid that particular
# kitchen, or you learn to generally be cautious on Wednesdays, and you
# resolve to go put your hand on stoves in other rooms (except maybe on Wednesdays),
# you'd be doing a pretty bad job of being a person.
# 
# To put it differently, results by themselves don't matter much for intelligence.
# You need to have a model of how you think those results depend on *other things*.
# Only then, you can decide to change those other things (like putting your hand on the stove)
# next time, and see if the results change in the way you expect.
#
# Google has written a new way of communicating with computers called Tensorflow,
# and it's a big system for talking to computers in a way where you always know
# how your eights were born, like whether your eight was really
#
# this * that * anotherthing (where "this" was 4.2 and "that" was 0.75 and "anotherthing" was 2.5396827)
#
# Programming that 
