#!/usr/bin/env python3

import os
import pickle
from collections import Counter
from think import Str

class C(Str):

    memory = {}
    long_term_memory = 'BRAIN'

    def __new__(cls, word):
        print('__new__', cls, word)
        if word in cls.memory:
            return cls.memory[word]
        self = super().__new__(cls, word)
        cls.memory[word] = self
        return self

    def __init__(self, word=None):
        super().__init__(word)
        self.counts = Counter()
        self.total = 0

    def connect(self, context):
        self.total += 1
        for other in context:
            self.counts[other] += 1
        return self

    def __getstate__(self):
        print("getstate:", self)
        return self.__dict__

    def __setstate__(self, dict):
        print("setstate:", dict)
        self.__dict__ = dict

    def __reduce__(self):
        tuple = (self.__class__, (self.object,), self.__getstate__())
        print(f"reduce:", self, tuple)
        return tuple

    def save(self):
        dirname = self.long_term_memory
        os.makedirs(dirname, exist_ok=True)
        pathname = os.path.join(dirname, f"{self.object}.pkl")
        with open(pathname, 'wb') as fp:
            pickle.dump(self, fp)

    @classmethod
    def load(cls, word):
        dirname = cls.long_term_memory
        pathname = os.path.join(dirname, f"{word}.pkl")
        if not os.path.exists(pathname):
            raise FileNotFoundError(pathname)
        with open(pathname, 'rb') as fp:
            self = pickle.load(fp)
        return self

if False:
    c = C('cake')
    c.counts['jesus'] += 1
    c.total = 42
    c.think()
    c.save()

c = C.load('cake')

