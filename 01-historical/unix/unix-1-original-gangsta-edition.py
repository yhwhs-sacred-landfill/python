#!/usr/bin/python3

import shlex
import subprocess

class M:

    """ A unix shell monad """

    # https://en.wikipedia.org/wiki/Monad_(functional_programming)

    def __init__(self, text = ""):
        self.text = text

    def __getattribute__(self, name):
        try:    return super().__getattribute__(name)
        except: return self.__getattribute_fallback__(name)

    # This is where the magic happens
    def __getattribute_fallback__(self, name):
        def cmd(arg = ''):
            p = subprocess.Popen([name] + shlex.split(arg), stdin = subprocess.PIPE, stdout = subprocess.PIPE)
            p.stdin.write(self.text.encode())
            p.stdin.close()
            s = p.stdout.read().decode()
            return self.__class__(s) # be monad-y :P
        return cmd

    def __repr__(self):
        return self.text


def echo(arg):
    return M().echo(arg)

def cat(arg):
    return M().cat(arg)

def find(arg):
    return M().find(arg)

def locate(arg):
    return M().locate(arg)

# Nice way to import unix commands as globals, but obscures how simple this module is.
#
#def use(cmd):
#    f = lambda arg: M().__getattribute__(cmd)(arg)
#    f.__name__ = cmd
#    globals()[cmd] = f
#
#use("echo")
#use("cat")
#use("find")
#use("locate")


cat("/etc/hosts").grep("Turing").sort()

cat("/usr/share/dict/cracklib-small").grep("something").tac()

M().cat("/etc/ld.so.conf").grep("-Po .../lib").sort().uniq()

cat("/etc/ld.so.conf").grep("-Po .../lib").sort().uniq().cowsay()
# Omg literally even *this* works. (*Hearts in the eyes emoji*)
# cat("/etc/ld.so.conf").grep("-Po .../lib").sort().uniq().xcowsay()

M().find('. -type f -name *.mp4').grep('-i stuff').sort().sed('s@.*/@@g')

# grep man pages
M().man("cowsay").grep("-C1 cowfile")

locate('*.webm').grep('something')

# Okay, *this* is how to use the library.
M("/etc/hosts").xargs('cat').grep("-P '^(\d{1,3}[.])\d{1,3}'").sort()

# We can decide to break out of the monadic do-stuff-chain at any time
# and start interacting with the rest of python, like lists and stuff.
list(map(M().basename, M().locate('*.webm').grep('stuff').text.split()))

# This works
M().locate('*.webm').grep('stuff').xargs('basename -a')

# This library makes me so goddamn happy...
M().locate('*.webm').grep('stuff').xargs('basename -a').base64().base64('-d')

# Holy shit this actually works. I fucking love this so much.
# 
# This works
# locate('*.webm').grep('stuff').xargs('vlc')
# 
# So does this
# locate('/dir/').grep('person').grep('mp4').sort().grep('keyword').xargs('vlc')

# This is definitely gonna be the first library I publish.


# Monadic Lift, for absolutely no reason, lol.
# 
# def f(s):
#     return s + "cake"
# 
# def Lift(f):
#     def F(S):
#         return M(f(S.text))
#     return F
# 
# Lift(f)(M('I like '))

# If we want to be pedantic about "really" being a monad (lol), change __init__ to this.
# If text is a string (usual case).
#if isinstance(text, str):
#    self.text = text
#
# If text is an M(...)
#elif isinstance(text, self.__class__):
#    self.text = text.text
#
# That's all. Any other case makes us non-monadic.
#else:
#    raise TypeError("Go home, {0}. You're drunk.".format(os.environ['USER'].capitalize()))
