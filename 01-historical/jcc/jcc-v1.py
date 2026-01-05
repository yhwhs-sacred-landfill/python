#!/usr/bin/python3

import string

# For debugging
#        try: self.i += 1
#        except: self.i = 0
#        if self.i < 10:
#            print("self.cur == %s" % self.cur)
#        else:
#            __import__("sys").exit(0)

class Tokenizer:

    identifier_head_chars = string.ascii_letters + "_"
    identifier_body_chars = string.digits + identifier_head_chars

    def __init__(self, fn):
        self.fn     = fn
        self.fp     = open(fn, 'r')

        # Trying to change the design to only use this
        self.code   = open(fn, 'r').read()
        self.pos    = 0
        self.cur    = self.code[self.pos]

        self.move()
        self.tokens = []

        # Tokenize file
        while True:
            try:    self.getNextToken()
            except: break

        print(self.tokens)

    def __call__(self):
        return self.tokens

    def __skipWhiteSpace(self):
        while self.cur in [' ', '\t', '\n']:
            self.move()

    def __skipComments(self):
        if self.get(2) == '//':
            while self.cur != '\n':
                self.move()
            self.move()
        if self.get(2) == '/*':
            while self.get(2) != '*/':
                self.move()
            self.move(2)


    def __skipWhiteSpaceAndComments(self):
        while self.cur in [' ', '\t', '\n', '/']:
            if self.cur == '/':
                self.__skipComments()
            if self.cur in [' ', '\t', '\n']:
                self.__skipWhiteSpace()

    def getNextToken(self):
        """Get the next token, and add it to the tokens list"""

        self.__skipWhiteSpaceAndComments()

        token = ''

        # Deal with identifiers
        if self.cur in self.identifier_head_chars:
            token = self.cur
            while self.fwdchar(len(token)) in self.identifier_body_chars:
                token  += self.fwdchar(len(token))

        # Deal with numerical constants
        elif self.cur in string.digits:
            token = self.cur
            while self.fwdchar(len(token)) in string.digits:
                token  += self.fwdchar(len(token))

        # Deal with string and character literals
        elif self.get(1) in "\'\"":
            token = delimiter = self.get(1)
            while not (
            (self.fwdchar(len(token)) == delimiter) and
            (self.fwdchar(len(token) - 1) != '\\' ) ):
                token  += self.fwdchar(len(token))

        # Deal with three-character tokens
        elif self.get(3) in ['<<=', '>>=']:
            token = self.get(3)

        # Deal with two-character tokens
        elif self.get(2) in [
        '==', '++', '--', '<<', '>>', '&&', '||', '<=', '>=', '->'
        '+=', '-=', '*=', '/=', '%=', '&=', '|=', '^=', '!=']:
            token = self.get(2)

        # Deal with one-character tokens
        elif self.get(1) in "{}()[].+-*/&|^%=;,<>":
            token = self.get(1)

        else:
            print("Token not recognized: %s" % hex(ord(token)))
            return False

        # If we got a token, add it to the list, and return True.
        # Return False when there are no more tokens.
        print("self.cur = %s (%s)" % (self.cur, len(self.cur)))

        self.move(len(token))
        self.tokens.append(token)

    def move(self, n = 1):
        """Advance n characters"""
        read = self.fp.read(n)
        self.cur = read[-1]

    def get(self, n = 1):
        """Return next n characters, including current character (ro)"""
        if n == 1: return self.cur
        saved = self.fp.tell()
        ahead = self.fp.read(n-1)
        self.fp.seek(saved)
        return self.cur + ahead

    def fwdchar(self, n = 1):
        """Return the nth character after current character (ro)"""
        return self.get(n+1)[-1]



tokenizer = Tokenizer("code.c")
tokens = tokenizer()







