#!/usr/bin/python3

import shlex
import subprocess

class Unix:

    """
    A unix shell monad:

    Cuz fuck it, it's either this or keep writing my dissertation,
    and I'm sick of experimental psychology and academia in general,
    so I'm just gonna take a break and write something weird
    as a form of catharsis or else I'll most likely snap and end
    up eating my hand.

    v 0.0.1-pre-alpha-r1
    """

    def __init__(self, text = ""):
        # Conceptually this is just "self.text = text", but with an
        # extra bit to ensure idempotence and make us monadic(-ish)
        self.text = text if not isinstance(text, self.__class__) \
                         else text.text

    def __getattribute__(self, name):
        try:    return super().__getattribute__(name)
        except: return self.__getattribute_as_unix_cmd__(name)

    # This is where the magic happens
    def __getattribute_as_unix_cmd__(self, name):
        def cmd(arg = ""):
            process = subprocess.Popen([name] + shlex.split(arg),\
                stdin = subprocess.PIPE, \
                stdout = subprocess.PIPE)
            self_as_text = self.text.encode()
            process.stdin.write(self_as_text)
            process.stdin.close()
            output_as_text = process.stdout.read().decode()
            output_as_unix = self.__class__(output_as_text)
            return output_as_unix # be monad-y :P
        return cmd

    def __repr__(self):
        return self.text

    # Turn ourselves into a Lines object.
    def lines(self, char = "\n"):
        return Lines(self.text.strip(char).split(char))

    # This isn't the primary intended usage of the API,
    # but if we want to get silly, we can do stuff like this:
    # cat('/etc/hosts') | "grep -Ev '^$|#|::'" | 'head -n1' | 'cowsay'
    def __or__(self, string):
        # strip the input so that piping into commands that
        # happen to start with spaces doesn't fail.
        # e.g., '  cowsay ' should be the same as 'cowsay'
        cmd_raw = string.strip(' ')
        i = cmd_raw.find(' ')
        if i > 0:
            cmd, args = (cmd_raw[:i], cmd_raw[i+1:])
            return getattr(self, cmd)(args)
        else:
            cmd = cmd_raw
            return getattr(self, cmd)()



class Lines(list):

    """
    A monad representing lines of text.

    This class collects operations commonly used on lists
    of lines of text: one of the conceptual primitives of
    unix shell programming.

    It's "monadic" in the sense that all its methods return
    an instance of itself, which is what allows for the nice
    "guaranteed composition" style of programming that makes
    the unix shell itself so pleasant to work with. The one
    exception to this is "join", which turns us back into a
    Unix() object, representing a simple string-like text stream.
    """

    def map(self, f):
        return self.__class__(map(f, self))

    def filter(self, f):
        return self.__class__(filter(f, self))

    def foreach(self, f):
        return self.__class__((f(line) for line in self))

    def nonempty(self):
        return self.__class__((line for line in self if line))

    def split(self, char = '\n'):
        cls = self.__class__
        return cls((cls(line.split(char)) for line in self))

    def join(self, char = '\n'):
        # When transitioning back to a unix object, append a
        # newline at the end if we're joining in the default way 
        # (namely: turning a list of lines into actual lines).
        # However, if called with any argument other than '\n', 
        # don't add an extra copy of char at the end. This seems like
        # a weird kludge at first glance, but in practice this is
        # almost always the desired behavior.
        end = '\n' if char == '\n' else ''
        return Unix(char.join(self) + end)

    def __getattribute__(self, name):
        try:    return super().__getattribute__(name)
        except: return self.__getattribute_as_unix_cmd__(name)

    # This is where the magic happens (again)
    def __getattribute_as_unix_cmd__(self, name):
        def cmd(arg = ""):
            process = subprocess.Popen([name] + shlex.split(arg), \
                stdin = subprocess.PIPE, \
                stdout = subprocess.PIPE)
            input_as_unix = self.join()
            input_as_text = input_as_unix.text.encode()
            process.stdin.write(input_as_text)
            process.stdin.close()
            output_as_text  = process.stdout.read().decode()
            output_as_unix  = Unix(output_as_text)
            output_as_lines = output_as_unix.lines()
            return self.__class__(output_as_lines) # be monad-y :P
        return cmd



# A more sane alias for the main class, if we feel like being sane:
Text = Unix

# Some aliases, for convenience.
def echo(arg):
    return Unix().echo(arg)

def cat(arg):
    return Unix().cat(arg)

def find(arg):
    return Unix().find(arg)

def locate(arg):
    return Unix().locate(arg)


# Here we go!...
def _examples():


    # Additional stuff we can do with this slightly fancier version:

    # If we decide in the middle of a pipeline that we'd prefer to
    # work with a list rather than a text stream, just type .lines()
    cat('/etc/hosts').grep('-v "#"').lines()


    # ...and then keep calling shell commands as long as you want.
    cat('/etc/hosts').grep('-v "#"').lines().grep('127')


    # To turn a list of lines back to a text stream, just type .join()
    cat('/etc/hosts').grep('-v "#"').lines().grep('127').join().sort()


    # The first grep in this example is called on a unix (i.e., Text)
    # object, the second grep is called on a Lines object, and
    # neither class has "grep" as an explicit method.
    # 
    # Unnecessary metaprogramming ftw! :D
    # 
    cat('/etc/hosts').grep("-v '#'").lines(
        ).grep('localhost').join().tr("-s ' '")


    # We can use it like this too.
    # Granted, this doesn't feel as clean, and it isn't the
    # intended use of the API, but whatever. My intentions
    # shouldn't affect what you do. So uh... here.
    cat('/etc/hosts') | "grep -v '#'" | "grep -v '^$'" \
    | "grep -v '^::'" | 'sort' | 'tr -s " "'

    # Okay, that's probably enough procrastinating for one day.
    # Back to work, I guess...

    # -J
