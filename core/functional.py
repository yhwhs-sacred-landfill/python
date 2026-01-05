#!/usr/bin/env python

# lines :: String -> [String]
lines = lambda str: str.split('\n')

# unlines :: [String] -> String
unlines = lambda lst: '\n'.join(lst)

# isNonEmpty :: String -> Bool
isNonEmpty = lambda str: str != ''

# getNonEmpty :: [String] -> [String]
getNonEmpty = lambda lst: list(filter(isNonEmpty, lst))

# getContents :: FileName -> String
def getContents(fn):
    f = open(fn, "r")
    s = f.read()
    f.close()
    return s


