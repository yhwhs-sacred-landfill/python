#!/usr/bin/env python2

# GLOB EXAMPLES
import os
import glob
os.chdir('/home/jason/Desktop')
print glob.glob('[oSI]*')

# REGEX EXAMPLES
import re
# Basically works like grep.
print re.findall('ca*t', 'ct cat caat cbt cct caaat')
print re.findall('ca*t', 'ct\ncat\ncaat\ncbt\ncct\ncaaat')

# However, '^' means the start of the string, not start of line.
print re.findall('^pie','cake\npie\nbeep\nboop')

# The kwarg "re.MULTILINE" or "re.M" makes it more grep-like
print re.findall('^pie','cake\npie\npies\nboop',re.M)

# Other than that, it's extremely familiar
print re.findall('^a[bc].*$','abc\nacb\nbac\nbca\ncab\ncba',re.M)
print re.findall('a/{2,4}b','a/b a//b a///b a////b a/////b')

# We can 'or' the flags together to apply both. re.I is grep -i
print re.findall('^pie$','cake\npIe\npie\nPIE\npies',re.M|re.I)

# The kwarg "re.DOTALL" or "re.S" matches across newlines!!!
# Let's use this to find urls
html = '"http://i.bo\nop\n.jpg" and stuff "http://i.bo\nop\n.png"'
urls_raw = re.findall('http[^"]*', html, re.M|re.S)
urls = map(lambda url: re.sub('\n', '', url), urls_raw)
print urls

# Another way: Find urls that aren't in quotes
html = 'http://i.bo\nop\n.jpg and stuff http://i.bo\nop\n.png'
re.findall('(http.*\.jpg|http.*\.png)', html, re.M|re.S)

# There's more than just findall. Let's look at match.
p = re.compile('[a-z]+')
m = p.match("tempo"); 
m.group(), m.start(), m.end(), m.span()

p = re.compile('\d+')
iterator = p.finditer('12 drummers drumming, \
                       11 pipers piping,     \
                       10 lords a-leaping')
for match in iterator:
    print match.group(), 'at location', match.span()


# LOOKAHEAD ASSERTIONS
# Say we want to split a filename into a basename and an extension
# Here's a simple first attempt
string = 'boop.txt\nautoexec.bat\ncake.bar'
re.findall('.*[.].*$', string,re.M)

# But what if we want to match anything whose extension is not bat?
# A negative lookahead assertion lets us accomplish this exclusion
re.findall('.*[.](?!bat$).*$', string, re.M)

# Positive lookahead assertions give us the opposite
re.findall('.*[.](?=bat$).*$', string, re.M)

# Let's try to use these to extend the url finder from earlier
html = 'http://i.bo\nop\n.jpg and stuff http://i.bo\nop\n.png'
urls_raw = re.findall('http[^ ]*[.](?=jpg|png)[^ ]*',html,re.M|re.S)
urls = map(lambda url: re.sub('\n', '', url), urls_raw)
print urls

# Find just the jpg's
re.findall('http.*\.(?=jpg)[^ "]*',html,re.M|re.S)

# Find everything but the jpg's
re.findall('http.*\.(!=jpg)[^ "]*',html,re.M|re.S)

# The gist of (?=...)
# Matches if ... matches next, but doesn’t consume any of the 
# string. This is called a lookahead assertion. For example, 
# Isaac (?=Asimov) will match 'Isaac ' only if it’s followed by 
# the word 'Asimov'. Neato!

# ALL THE METACHARACTERS
# . ^ $ * + ? { } [ ] \ | ( )

# CHARACTER CLASSES

# \d == [[:digit:]]         # Any digit
# \D == [^[:digit:]]        # Non digit
# \s == [ \t\n\r\f\v]       # Any whitespace
# \S == [^ \t\n\r\f\v]      # Non whitespace
# \w == [a-zA-Z0-9_]        # Any alphanumeric
# \W == [^ \t\n\r\f\v]      # Non alphanumeric
#
# \A    # Matches only at the beginning of the string
# \Z    # Matches only at the end of the string
# \b    # Word boundary. Words are alphanumeric strings
# \B    # Anything except a word boundary.
#
# These classes can be used inside character classes
# e.g., [\s,.] matched any whitespace, or ',' or '.'
