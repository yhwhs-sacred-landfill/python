#!/usr/bin/python3

# Metaclass one-liner
type('',(type,),dict(__new__ = lambda c,n,b,d: type.__new__(c,n,b,d)))('',(),dict(x='yobitch!'))().x

# Even better: A metaclass with a nontrivial __new__
type('',(type,),dict(__new__=lambda c,n,b,d: type.__new__(c,n,b,d) if not print("In metaclass's __new__") else None))('',(),dict(x='yobitch!'))().x
