#!/usr/bin/env python3

"""
    How to use undefined variable names in a class body (inspired by Sly).
"""

class TokenStr(str):

    def __new__(cls, value, key=None):
        self = super().__new__(cls, value)
        self.key = key
        return self


class LexerMetaDict(dict):

    def __getitem__(self, key):
        if key not in self:
            return TokenStr(key, key)
        else:
            return super().__getitem__(key)


class LexerMeta(type):

    @classmethod
    def __prepare__(meta, name, bases):
        d = LexerMetaDict()
        return d

    def __new__(meta, clsname, bases, attributes):
        # modify attributes here if you want
        assert type(attributes) == LexerMetaDict
        cls = super().__new__(meta, clsname, bases, attributes)
        return cls

class Lexer(metaclass=LexerMeta):
    tokens = {ONE, TWO, THREE}
    CAKE = PIE

