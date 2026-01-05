A unix shell monad: cuz why the hell not
========================================

This API is ridiculous and I love it.

This is a small class that lets us call arbitrary shell commands as
methods on text objects (so basically, the unix shell, where dots act
like pipes and method names are commands)

In the slightly more bloated version, we can do the same thing while 
also switching back and forth between text objects on the one hand, 
and lists of lines of text on the other, if we want.

As bad of an idea as this sort of thing is for production code,
I've found it really helpful for exploratory programming, goofing 
around, making bad decisions, and other situations where you just 
want to get something up and running quick.

Dependencies (... or something like that)
----------------------------------------
Seeing as this is implemented in barely any lines of code,
we're obviously not actually reimplementing coreutils,
so your OS had better already contain the commands you're calling
as methods or else this isn't gonna work even a little bit.

Bugs (a.k.a. Features)
----------------------
Currently this only works interactively. That's not so bad, b/c we 
probably don't want this sort of thing to end up in production code.
However, it would be nice to figure out where that limitation comes 
from, and maybe fix it, if we could do so without deviating too far
from the current minimalist aesthetic (or like, a less pretentious
way of saying that (is this making sense? (eh, whatever, you know
what I mean...)))

Wtf are you talking about dude, just tell me how to use this
------------------------------------------------------------

Gladly :)

Choose your own adventure:

To see the code:
    head over to unix.py

To see how to use it:
    head over to examples.py

To see a slightly more bloated version:
    head over to slightly_more_bloated_version


Alright, my job is done here.

Sincerely,

~README.md
