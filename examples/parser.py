#!/usr/bin/env python3

# Make a parser for notes written in your own syntax :)
# This is a half-complete step towards a minimal example.
# The CEP meeting ended while I was making it class-based
# And then I had to do other stuff. Continue later, biatch!

class Parser:

    def __init__(self):
        parsed = []
        level = 0
        
    def down(self):
        self.level += 1

    def up(self):
        self.level -= 1

p = Parser()

def _intoNewNode(line, parsed):
    parsed.append((line, []))

def _intoSubNode(line, parsed):
    parsed[-1][-1].append((line, []))

def _intoCurNode(line, parsed):
    parsed[-1][-1].append(line)

def _parseLine(line, parsed, char='#'):
    if line[0] == char:
        _intoNewNode(line, parsed)
    elif line[0] == '%':
        _intoSubNode(line, parsed)
    else:
        _intoCurNode(line, parsed)
    return parsed

def parse(lines):
    parsed = []
    for n in range(len(lines)):
        parsed = _parseLine(lines[n], parsed)
    return parsed

parsed = parse(getNonEmpty(lines(getContents(input("Give me a file name: ")))))
for item in parsed:
    print(item)


