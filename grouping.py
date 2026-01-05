#!/usr/bin/python3

# Get a list of words
import re
lines = open('/etc/passwd').read().split('\n')
words = [re.match('^[^:]*', line).group() for line in lines if line]

# The dumbest way:
d = {}
for word in words:
    key = len(word)
    if key not in d:
        d[key] = []
    d[key].append(word)

for k,v in d.items(): print(k,v)

# Better: using setdefault
d = {}
for word in words:
    key = len(word)
    d.setdefault(key, []).append(word)

for k,v in d.items(): print(k,v)

# Using a defaultdict
from collections import defaultdict
d = defaultdict(list, {})
for word in words:
    key = len(word)
    d[key].append(word)

for k,v in d.items(): print(k,v)

# Using a defaultdict: all at once
[   d[len(w)].append(w) for w in words
    for d in [defaultdict(list, {})]    # emulating Haskell's "where"
]

for k,v in d.items(): print(k,v)

# Even sillier: emulating Haskell's "where" statement
(lambda f, d:
    [d[f(w)].append(w) for w in words]
)(
    len, defaultdict(list,{})
)

for k,v in d.items(): print(k,v)

