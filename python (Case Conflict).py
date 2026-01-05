#!/usr/bin/env python

import re
import sys
import shlex
import asyncio
import textwrap
import functools
import subprocess

PIPE = subprocess.PIPE

def cls(func):
    @functools.wraps(func)
    def wrapper(self, *args, **kwds):
        result = func(self, *args, **kwds)
        return self.__class__(result)
    return wrapper


def match(regex, fmt):
    if not (match := re.match(regex, fmt)):
        return None
    a, b = match.span()
    if a != 0:
        return None
    return fmt[a:b]


class Pipe:

    def __init__(self, left, right):
        self.lcmd = left.to_bash()
        self.rcmd = right.to_bash()

    def run(self, stdin=PIPE, stdout=PIPE, stderr=PIPE):
        self.rproc = self.rcmd.run(stdin=PIPE, stdout=stdout, stderr=PIPE)
        self.lproc = self.lcmd.run(stdin=stdin, stdout=self.rproc.stdin, stderr=self.rproc.stderr)
        self.stdin  = self.lproc.stdin
        self.stdout = self.rproc.stdout
        self.stderr = self.rproc.stderr
        return self

    def communicate(self, input=None, timeout=None):
        stdout, stderr = self.rproc.communicate(input=input, timeout=timeout)
        if stderr:
            print(stderr, file=sys.stderr)
        return stdout

    def result(self):
        return self.communicate().decode().strip()


class Language(str):

    def __new__(cls, source):
        self = super().__new__(cls, source)
        return self

    @cls
    def dedent(self):
        return textwrap.dedent(self).strip('\n')

    def to_bash(self):
        raise NotImplementedError

    def run(self, stdin=PIPE, stdout=PIPE, stderr=PIPE):
        cmd = self.to_bash()
        return subprocess.Popen(cmd, shell=True, stdin=stdin, stdout=stdout, stderr=stderr)

    def __or__(self, other):
        return Pipe(self, other)


class Bash(Language):

    @cls
    def split(self):
        return shlex.split(self)

    @cls
    def quote(self):
        return shlex.quote(self)

    @cls
    def dedent(self):
        return textwrap.dedent(self).strip('\n')

    def to_bash(self):
        return self

    def __format__(self, fmt=''):
        n = 0
        code = self

        while n < len(fmt):
            fmt = fmt[n:]
            if (token := match('[:]', fmt)):
                pass
            elif (token := match('[<]', fmt)):
                code = code.dedent()
            else:
                raise ValueError(f"Unrecognized format: {fmt}")
            n += len(token)
        return code


class Python(Language):

    def __format__(self, fmt=''):
        n = 0
        code = self

        while n < len(fmt):
            fmt = fmt[n:]
            if (token := match('[:]', fmt)):
                pass
            elif (token := match('[<]', fmt)):
                code = code.dedent()
            elif (token := match('[$]|bash(?=\W)', fmt)):
                fmt = fmt[len(token):]
                return code.to_bash().__format__(fmt)
            else:
                raise ValueError(f"Unrecognized format: {fmt}")
            n += len(token)
        return Python(code)

    def to_bash(self, python='python', options='',
                top_eof='"EOF"', bottom_eof='EOF',
                arrows='<<') -> Bash:

        source = format(self, '<')
        heredoc = Bash(f"""
        {python} {options}{arrows} {top_eof}
        {{source}}
        {bottom_eof}
        """)
        heredoc = format(heredoc, '<')
        heredoc = heredoc.format(source=source)
        return Bash(heredoc)


if __name__ == '__main__':

    python = Python("""
    def sup():
        return "Sup bitches?"
    print(sup())
    """)

    bash = Bash("cowsay")

    pipe = (python | bash).run()

    result = pipe.result()
    print(result)


