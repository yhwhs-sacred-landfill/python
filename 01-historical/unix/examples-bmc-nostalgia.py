#!/usr/bin/python3

from unix import unix

# Example: How to use this.
unix().cat('/etc/hosts').grep('-v "#"').sort().uniq()

# That almost makes me happy, but the beginning could be better...

# If we don't feel like typing that unix() thing at the beginning,
# we can just use some of those little convenience aliases we
# defined in the main file.
from unix import echo, cat, find, locate

# Ahh... much better :)
cat('/etc/hosts').grep('-v "#"').sort().uniq()


# We can get arbitrarily silly with this:
cat('/etc/os-release').grep('-Po (?<=^NAME=).*').sed("'s/.*/Hello, & User!/'").cowsay()


# If the above example didn't work, it's most likely because
# you don't have cowsay, in which case I suggest you stop
# what you're doing and go fix that immediately.


# (Narrator: Time passes...)


# Okay, welcome back.

# Reader: I never left.

# Me: Yeah, I know. That's because you already have cowsay.

# Reader: How do you know?

# Me: Because I know you. You're one of the good ones, dear reader.
# Nothing like those other readers who don't understand us.
# I know you. And you know me. We've always known each other.
# You just don't remember yet. But whatever, don't worry about that.
#
# The memories will come back...
#
# eventually...
#
# with time...


# Reader: o_O

# Me: Forget it, let's keep moving...

# (Narrator: The Author and Reader exchange a knowing glance before
#  picking up where they'd previously left off in the code.)


# Got a long pipeline, but want to stick to an N character line limit?
# Just put linebreaks in goofy places like they do in node.js. :D
cat('/etc/os-release')\
  .grep('-Po (?<=^NAME=).*')\
  .sed("'s/.*/Hello, & User!/'")\
  .cowsay()


# And finally:
# Modify and uncomment the following example
# to open all your favorite porn in vlc. :P
# locate('-i "INSERT_NAME_OF_DESPICABLE_ACTIVITY"').grep("-Ei '[.](mp4|flv|webm|avi)'").xargs('vlc')


# Alright, so that's the simplest version.

# There's a slightly more complicated version if you're still
# not sick of this.

# It's basically just the simple version, but with extra
# unnecessary stuff (i.e., "features")

# Anyways, there's the code and how to use it.
# Hope it helps you do a thing. :)

# -J
