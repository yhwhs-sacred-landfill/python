#!/usr/bin/env python3

import re
from sly import Lexer, Parser

class Host:

    def __init__(self, ip, name):
        self.ip = ip
        self.name = name

    def __repr__(self):
        cls_name = self.__class__.__name__
        return f"{cls_name}(name={self.name}, ip={self.ip})"


class HostsLexer(Lexer):

    tokens = {IP, HOSTNAME, EOL}

    IP        = r'\d{1,3}[.]\d{1,3}[.]\d{1,3}[.]\d{1,3}'
    HOSTNAME  = r'[a-zA-Z][a-zA-Z0-9.]+'
    EOL       = r'\n+'

    ignore = ' \t'

    def EOL(self, t):
        self.lineno += t.value.count('\n')
        return t

    #ignore_newlines = r'\n+'
    ignore_comment  = r'\#.*'

    #def ignore_newlines(self, t):
    #    self.lineno += t.value.count('\n')

    def error(self, t):
        print("Illegal character '%s'" % t.value[0])
        self.index += 1


class HostsParser(Parser):

    tokens = HostsLexer.tokens

    debugfile = 'parser.out'

    # MORAL:
    # To make life easy, either:
    # (1) make at least one token in the decorator argument concrete, or
    # (2) define an intermediate type that only constructs from certain concrete types.

    def __init__(self):
        self.hosts = {}

    @_('EOL')
    def null(self, p):
        return p.EOL

    @_('IP', 'HOSTNAME')
    def term(self, p):
        return p[0]

    @_('term')
    def expr(self, p):
        return p.term

    @_('null term')
    def expr(self, p):
        return p.term

    @_('expr term')
    def expr(self, p):
        val = p.expr
        while val in self.hosts:
            val = self.hosts[val]
        self.hosts[p.term] = val
        return val

    @_('expr EOL', 'null EOL')
    def null(self, p):
        return p.EOL

    def error(self, p):
        if p is None:
            print('End of file')
            return
        print('error', p.value)
        return p

content = open("/etc/hosts").read()
lexer = HostsLexer()
parser = HostsParser()

tokens = list(lexer.tokenize(content))
for token in tokens:
    print(token)

result = parser.parse(lexer.tokenize(content))
for key, value in parser.hosts.items():
    #print(Host(value, key))
    print(f"{key!r} -> {value!r}")

