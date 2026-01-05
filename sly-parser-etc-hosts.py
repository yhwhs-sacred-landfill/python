#!/usr/bin/env python3

import re
from sly import Lexer, Parser

class Host:

    def __init__(self, hostname, ip, aliases=None):
        self.ip = ip
        self.hostname = hostname
        self.aliases = [] if aliases is None else aliases

    def __repr__(self):
        cls_name = self.__name__
        return f"{cls_name}(hostname={self.hostname}, ip={self.ip})"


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
        return None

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
        self.hosts[p.term] = p.expr
        return p.expr

    @_('expr EOL', 'null EOL')
    def null(self, p):
        return p.EOL

    def error(self, p):
        if p is None:
            print('End of file')
            return
        print('error', p.value)
        #self.errok()
        return p

content = open("/etc/hosts").read()
lexer = HostsLexer()
parser = HostsParser()

tokens = list(lexer.tokenize(content))
for token in tokens:
    print(token)

result = parser.parse(lexer.tokenize(content))
for key, value in parser.hosts.items():
    print(f"{key!r} -> {value!r}")

