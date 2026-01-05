#!/usr/bin/python3

import re
import copy


class TokenStr(str):

    @staticmethod
    def __new__(cls, value, key=None, remap=None):
        print(f"TokenStr __new__({cls}, {value}, key={key}, remap={remap})")
        self = super().__new__(cls, value)
        self.key = key
        self.remap = remap
        return self

    # Implementation of TOKEN[value] = NEWTOKEN
    def __setitem__(self, key, value):
        print(f"TokenStr __setitem__({key}, {value})")
        if self.remap is not None:
            self.remap[self.key, key] = value

    # Implementation of del TOKEN[value]
    def __delitem__(self, key):
        print(f"TokenStr __delitem__({key})")
        if self.remap is not None:
            self.remap[self.key, key] = self.key


class _Before:
    def __init__(self, tok, pattern):
        print(f"_Before __init__({tok}, {pattern})")
        self.tok = tok
        self.pattern = pattern


class LexerMetaDict(dict):

    def __init__(self):
        print(f"LexerMetaDict __init__()")
        self.before = { }
        self.delete = [ ]
        self.remap = { }

    def __setitem__(self, key, value):
        print(f"LexerMetaDict __setitem__({key}, {value})")
        if isinstance(value, str):
            value = TokenStr(value, key, self.remap)
            
        if isinstance(value, _Before):
            self.before[key] = value.tok
            value = TokenStr(value.pattern, key, self.remap)
            
        if key in self and not isinstance(value, property):
            prior = self[key]
            if isinstance(prior, str):
                if callable(value):
                    value.pattern = prior
                else:
                    raise AttributeError(f'Name {key} redefined')

        super().__setitem__(key, value)

    def __delitem__(self, key):
        print(f"LexerMetaDict __delitem__({key})")
        self.delete.append(key)
        if key not in self and key.isupper():
            pass
        else:
            return super().__delitem__(key)

    def __getitem__(self, key):
        print(f"LexerMetaDict __getitem__({key})")
        if key not in self and key.isupper() and key[:1] != '_':
            return TokenStr(key, key, self.remap)
        else:
            return super().__getitem__(key)

class LexerMeta(type):

    @classmethod
    def __prepare__(meta, name, bases):
        print(f"LexerMeta __prepare__({meta}, {name}, {bases})")
        d = LexerMetaDict()

        def _(pattern, *extra):
            patterns = [pattern, *extra]
            def decorate(func):
                pattern = '|'.join(f'({pat})' for pat in patterns )
                if hasattr(func, 'pattern'):
                    func.pattern = pattern + '|' + func.pattern
                else:
                    func.pattern = pattern
                return func
            return decorate

        d['_'] = _
        d['before'] = _Before
        return d

    def __new__(meta, clsname, bases, attributes):
        print(f"LexerMeta __new__({meta},{clsname},{bases},{attributes})")
        del attributes['_']
        del attributes['before']

        # Create attributes for use in the actual class body
        cls_attributes = {
            str(key): str(val) if isinstance(val, TokenStr) else val
            for key, val in attributes.items()
        }
        cls = super().__new__(meta, clsname, bases, cls_attributes)

        # Attach various metadata to the class
        cls._attributes = dict(attributes)
        cls._remap = attributes.remap
        cls._before = attributes.before
        cls._delete = attributes.delete
        return cls

class Lexer(metaclass=LexerMeta):
    print("Lexer class body")


class MyLexer(Lexer):

    print("MyLexer class body")

    tokens = { NAME, AGE, SEX }

    print('cake' in tokens)
    NAME = TokenStr('cake', 'cake', {'NAME': 'cake'})
    print(NAME in tokens)

    print("Beazley magic accomplished")

