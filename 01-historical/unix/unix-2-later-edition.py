#!/usr/bin/env python3

import shlex
import subprocess

__all__ = ['text', 'lines', 'unix']

class text:

    """ A unix shell monad """

    def __init__(self, text = ""):
        # conceptually just "self.text = text"
        # but with an extra bit to ensure
        # idempotence and make us monadic(-ish).
        self.text = text if not isinstance(text, self.__class__) else text.text

    def __getattribute__(self, name):
        try:    return super().__getattribute__(name)
        except: return self.__getattribute_as_unix_cmd__(name)

    # this is where the magic happens
    def __getattribute_as_unix_cmd__(self, name):
        def cmd(arg = ""):
            process = subprocess.Popen(
                [name] + shlex.split(arg),
                stdin = subprocess.PIPE,
                stdout = subprocess.PIPE
            )
            self_as_text = self.text.encode()
            process.stdin.write(self_as_text)
            process.stdin.close()
            output_as_text = process.stdout.read().decode()
            return self.__class__(output_as_text) # be monadic
        return cmd

    def __repr__(self):
        return self.text

    def lines(self, char = "\n"):
        # turn ourselves into a lines object
        return lines(self.text.strip(char).split(char))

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


class lines(list):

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
    text() object, representing a simple string-like text stream.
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
        return self.__class__(
            self.__class__(line.split(char)) for line in self
        )

    def join(self, char = '\n'):
        """
            Transforms a unix.lines object back into
            a unix.text object containing the same lines.

            When transitioning back to a text object,
            append a newline at the end if we're joining
            in the default way: namely, turning a list of
            lines into actual lines.

            If called with any argument other than '\n',
            don't add an extra copy of char at the end.
            This seems like a kludge at first glance,
            but in practice this is almost always the
            desired behavior.
        """
        end = '\n' if char == '\n' else ''
        return text(char.join(self) + end)

    def __getattribute__(self, name):
        try:    return super().__getattribute__(name)
        except: return self.__getattribute_as_unix_cmd__(name)

    # this is where the magic happens (again)
    def __getattribute_as_unix_cmd__(self, name):
        def cmd(arg = ""):
            process = subprocess.Popen(
                [name] + shlex.split(arg),
                stdin = subprocess.PIPE,
                stdout = subprocess.PIPE
            )
            input_as_unix = self.join()
            input_as_text = input_as_unix.text.encode()
            process.stdin.write(input_as_text)
            process.stdin.close()
            output_as_text  = process.stdout.read().decode()
            output_as_unix  = text(output_as_text)
            output_as_lines = output_as_unix.lines()
            return self.__class__(output_as_lines) # be monadic
        return cmd

# an alias for the main class
unix = text

# not necessary at all, but we can make the first call
# of each line a bit nicer by defining some "aliases" (lol).
def echo(s): return unix().echo(s)
def cat(s): return unix().cat(s)
def find(s): return unix().find(s)
def locate(s): return unix().locate(s)


def _examples():

    # this is ridiculous and I love it.

    # we can call arbitrary unix commands as methods on text streams
    # or on lists of lines of text.

    # also, seeing as this is implemented in barely any lines of 
    # code, we're obviously not actually reimplementing coreutils,
    # so your os had better be unix-y enough or this isn't gonna work
    # even a little bit.

    # example: How to use this.
    cat('/etc/hosts').grep("-v '#'").tr("-s ' '")

    # we can get arbitrarily silly with this.

    # want stick to an 80 character line limit?
    # Just indent like an es6 promise junkie.
    cat('/etc/os-release')\
        .grep('-Po (?<=^NAME=).*')\
        .sed("'s/.*/Hello, & User!/'")\
        .cowsay()

    # if we decide in the middle of a pipeline that we'd prefer
    # to work with a list rather than a text stream, just type .lines()
    cat('/etc/hosts').grep("-v '#'").lines().grep("-E '^127'")

    # to turn back from a list of lines to a text stream, just type .join()
    cat('/etc/hosts').grep("-v '#'").lines().grep("-E '^127'").join().sort()

    # note: The first grep in this example is called on a unix.text object,
    # the second grep is called on a lines object, and neither class has
    # an explicit "grep" method. Both simply perform attribute lookup in $PATH.
    unix().cat('/etc/hosts').grep("-v '#'").lines()\
        .grep('localhost').join().tr("-s ' '")

    # we can use it like this too.
    cat('/etc/hosts') | "grep '192'" | "sort" | "uniq" | "tr -s ' '"

    # or like this
    (cat('/etc/hosts') | "grep '192'" | "sort" | "uniq" | "tr -s ' '").lines()

    # embarrass yourself in public :D
    locate('-i "INSERT_NAME_OF_DESPICABLE_ACTIVITY"')\
        .grep("-Ei '[.](mp4|flv|webm|avi)'")\
        .xargs('vlc')

    # have fun :)
    # -J

if __name__ == '__main__':
    _examples()
