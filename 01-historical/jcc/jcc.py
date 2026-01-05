#!/usr/bin/python3

import string

class Tokenizer:

    ident_headchars = string.ascii_letters + "_"
    ident_bodychars = string.ascii_letters + "_" + string.digits

    # Using @classmethod to provide an alternate constructor
    @classmethod
    def tokenizeFile(cls, fn):
        return cls(fn).tokens

    @property
    def cur(self):
        """Try to return current character. If this fails, we're done."""
        try:                return self.code[self.pos]
        except IndexError:  return None

    def __init__(self, fn):
        self.code   = open(fn, 'r').read().strip()
        self.pos    = 0
        self.tokens = []

        while self.cur != None:
            self.getNextToken()


    def skipWhiteSpaceAndComments(self):
        while self.cur in [' ', '\t', '\n', '/']:
            # Deal with // comments
            if self.get(2) == '//':
                while self.cur != '\n': self.move()
                else: self.move()
            # Deal with /**/ comments
            elif self.get(2) == '/*':
                while self.get(2) != '*/': self.move()
                else: self.move(2)
            # Deal with whitespace
            elif self.cur in [' ', '\t', '\n']:
                while self.cur in [' ', '\t', '\n']: self.move()
            else:
                import sys
                sys.exit("Weird whitespace situation encountered.")

    def getNextToken(self):
        """Get the next token, and add it to the tokens list"""

        self.skipWhiteSpaceAndComments()
        token = ''

        # Deal with identifiers
        if self.cur in self.ident_headchars:
            while self.code[self.pos+len(token)] in self.ident_bodychars:
                token += self.code[self.pos+len(token)]

        # Deal with numerical constants
        elif self.cur in string.digits:
            while self.code[self.pos+len(token)] in string.digits:
                token += self.code[self.pos+len(token)]

        # Deal with string and character literals
        elif self.cur in "\'\"":
            token = delimiter = self.cur
            self.move()
            while self.cur != delimiter:
                token += self.cur
                self.move()
            token += self.cur
            self.move()

        # Deal with three-character tokens
        elif self.get(3) in ['<<=', '>>=']:
            token = self.get(3)

        # Deal with two-character tokens
        elif self.get(2) in [
        '==', '++', '--', '<<', '>>', '&&', '||', '<=', '>=', '->'
        '+=', '-=', '*=', '/=', '%=', '&=', '|=', '^=', '!=']:
            token = self.get(2)

        # Deal with one-character tokens
        elif self.get(1) in "{}()[].+-*/&|^%=;,<>?:!~":
            token = self.get(1)

        else:
            import sys
            sys.exit("Token not recognized: %s" % hex(ord(token)))

        self.move(len(token))
        self.tokens.append(token)

    def move(self, n = 1):
        """Advance n characters"""
        self.pos += n

    def get(self, n = 1):
        """Return next n characters, including current character (ro)"""
        return self.code[self.pos : self.pos + n]


class Parser:

    def __init__(self, tokens):
        self.tokens = tokens



# The one-step way, using a classmethod
tokens = Tokenizer.tokenizeFile("code.c")
print(tokens)




