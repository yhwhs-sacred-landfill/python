#!/usr/bin/python3

# Nested scopes. PEP 3104: http://legacy.python.org/dev/peps/pep-3104/
# ====================================================================
# Using the nonlocal keyword (new to python 3) to allow assignment
# to variables in an outer (but non-global) scope.
#
# Recall: In the talk "Advanced Python or Understanding Python," 
# Thomas Wouters talked about the nested scopes idea, mentioned that it
# would be a straight-forward language extension, and mentioned that 
# python would probably be getting syntax to assign to outer scopes in
# the future. This is that!

x = 123

def chatty(f):
    def F(*args, **kwargs):
        _gre, _blu, _whi = '\033[01;32m','\033[01;34m','\033[00m'
        print("%sEntering %s%s"   % (_gre, f.__name__, _whi))
        f(*args, **kwargs)
        print("%sLeaving %s%s\n" % (_blu, f.__name__, _whi))
    return F

@chatty
def nested_scopes_normal():
    x = 69
    print("In outer scope: x = %s" % x)
    def inner():
        x = 666
        print("In inner scope: x = %s" % x)
    inner()
    print("In outer scope: x = %s" % x)

@chatty
def nested_scopes_with_nonlocal():
    x = 69
    print("In outer scope: x = %s" % x)
    def inner():
        nonlocal x  # Gedit won't highlight "nonlocal" yet. Vim does ;)
        x = 666
        print("In inner scope: x = %s" % x)
    inner()
    print(globals()['x'])
    print("In outer scope: x = %s" % x)

@chatty
def nested_scopes_with_global():
    x = 69
    print("In outer scope: (local) x = %s" % x)
    def inner():
        global x
        print("In inner scope: (global) x = %s" % x)
        print("In inner scope, changing value of x")
        x = 777
        print("In inner scope: (global) x = %s" % x)
        print("[+] Another way to get and set globals")
        print("In inner scope: setting globals()['x'] = 789")
        globals()['x'] = 789
        print("In inner scope: (global) x = %s" % x)
    inner()
    print("In outer scope: (local) x = %s" % x)

print("In global scope: x = %s\n" % x)
nested_scopes_normal()
print("In global scope: x = %s\n" % x)
nested_scopes_with_nonlocal()
print("In global scope: x = %s\n" % x)
nested_scopes_with_global()
print("In global scope: x = %s"   % x)
