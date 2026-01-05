#!/usr/bin/python3

import queue
import tokenize

expression1 = "a + b * c"
expression2 = "a * b + c"
expression3 = "a * b + c * d + e * a + b * c"
expression4 = "aa * bb + cc"
expression5 = "ab + ba * abba"


class Parser:

    def __init__(self, expression):

        self.raw_expression = expression

        self.term_queue = queue.Queue()
        self.op_stack = queue.LifoQueue()

        self.position = 0

        self.op_precendence = {
            '+': 1,
            '*': 2,
        }

        self.ops = set(self.op_precendence.keys())

        self.tokens = self.tokenize()

        self.parsed = self.parse_expression(self.tokens)


    def is_op(self, token):
        return token in self.ops


    def parse_expression(self, tokens):

        output = []

        for token in tokens:

            if self.is_op(token):
                if  (self.op_stack.qsize() >= 1) and (self.term_queue.qsize() >= 2):
                    top_op = self.op_stack.get()
                    if (self.op_precendence[token] > self.op_precendence[top_op]):
                        a = self.term_queue.get()
                        b = self.term_queue.get()
                        output.extend([a, b, top_op])
                    else:
                        output.append(top_op)
                else:
                    pass
                self.op_stack.put(token)

            else:
                self.term_queue.put(token)

            print('='*42)
            print(self.op_stack.queue)
            print(self.term_queue.queue)

        while self.op_stack.qsize() > 0:
            output.extend([self.term_queue.get(), self.op_stack.get()])

        return output


    def tokenize_identifier(self, position):
        start_position = position
        done = False
        istoken = lambda x: x.isidentifier() or x.isalnum()
        while position < len(self.raw_expression) and istoken(self.raw_expression[position]):
            position += 1
        end_position = position + 1
        token = self.raw_expression[start_position:end_position]
        self.position = end_position
        return token

    def tokenize(self):

        tokens = []
        done = False

        while not done:

            char = self.raw_expression[self.position]

            if char.isspace():
                self.position += 1
                continue

            elif char.isidentifier():
                token = self.tokenize_identifier(self.position)

            elif char in self.ops:
                token = char
                self.position += 1

            else:
                raise ValueError(f"Unrecognized term at {self.position}")

            tokens.append(token)

            if self.position >= len(self.raw_expression):
                done = True

        return tokens
