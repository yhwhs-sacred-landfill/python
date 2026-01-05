#!/usr/bin/env python

"""
Irregular Expressions
=====================

Suppose we want to extract a bunch of substrings from a larger string,
and we're trying to infer the structure of the substrings from examples.

The typical example looks like:

'ABC 123:45-2024'

or

'XYZ 22:42 1987'

Some regexes that match both strings are

0. r'.*'

1. r'([A-Z]+)(\s+)(\w+)(:)(\w+)([ -])(\w+)'

2. r'(\w+)(\s+)(\w+)(:)(\w+)([ -])(\w+)'

3. r'(ABC|XYZ)( )(123|22)(:)(45|42)(-| )(2024|1987)'

The first one is "clearly underfit."
The final one is "clearly overfit."
The middle two both seem to be "reasonable code."

However, whenever we're inferring a pattern from examples,
there are some positive matches we would object to if we saw them,
for example, if we encountered a match for which the first matched
group (the 'ABC' is, in the first example) was a million
characters long, it is unlikely we would count this as a
"true positive" match, even though it matches both regexes.

In other words, there is no way with regexes to express approximate
desires, soft requests, or the penalty that a candidate match should
incur if we observe one character class in a given position instead
of the one we asked for.

Goal: Either find existing libraries that offer this kind of
functionality, or implement this functionality below. We want
the same expressiveness as regular expressions, but also the
added ability to express soft constraints and vary the amount
that they should penalize a given candidate match at the
character class level. We should also have the ability to
define our own character classes, and the penalty for deviating
from them in various directions. There should be a default penalty
for between-class deviation, and the ability to easily override
the transition from one class to another either by hard-coded
name or custom name.
"""

import string

class IrregularGrammar:
    def __init__(self, *args, **kwds):
        if not args and not kwds:
            args = ('ascii_lowercase', 'ascii_uppercase', 'digits', 'punctuation', 'whitespace')
        self.classes = {}
        for k in args:
            self.classes[k] = getattr(string, k)
        for k,v in kwds.items():
            self.classes[k] = v

    def __repr__(self):
        cls = self.__class__.__name__
        keys = ', '.join(f'{k!r}' for k in self.classes.keys())
        return f"{cls}({keys})"

    def classify(self, s):
        classes = [(c, self.classify_character(c)) for c in s]
        return classes

    def parse(self, s):
        classes = self.classify(s)
        classes.append((None, None))
        curr_cls = None
        curr_run = []
        runs = []
        for c, cls in classes:
            if cls == curr_cls:
                curr_run.append(c)
            else:
                if curr_cls is not None:
                    runs.append((curr_run, curr_cls))
                curr_run = []
                curr_run.append(c)
                curr_cls = cls
        return runs

    def classify_character(self, c):
        for k, v in self.classes.items():
            if c in v:
                return k
        else:
            raise ValueError(f"Could not classify: {c!r}")


g = IrregularGrammar()
g.classify("ISO 421:12-2014")
g.parse("ISO 421:12-2014")
