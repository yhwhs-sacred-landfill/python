#!/usr/bin/python3

import os
import re
import random

from abc import abstractmethod
from abc import abstractproperty

from operator import add

from functools import lru_cache
from functools import reduce

from collections import Counter
from collections import defaultdict


class ExceptionType(BaseException):

    def __init__(self, exc, cause):
        self.type = exc.__class__.__name__
        self.args = exc.args
        self.cause = cause

    def __eq__(self, other):
        if not isinstance(other, ExceptionType):
            other = self.__class__(other)
        condition_1 = self.args[0] == other.args[0]
        condition_2 = self.type == other.type
        if condition_1 and condition_2:
            return True
        else:
            return False

    def __hash__(self):
        return hash(repr(self))

    def show(self):
        cause_type = self.cause.__class__.__name__
        cause_name = repr(self.cause)
        return f"{self.type}({cause_type} {cause_name} : {self.args[0]})"

    def __repr__(self):
        cause_type = self.cause.__class__.__name__
        cause_name = repr(self.cause)
        return f"{self.type}({cause_type} {cause_name} : {self.args[0]})"


class Adjective:

    def __init__(self, fn, name, type):

        self.fn = fn
        self.name = name
        self.type = type

        self._input_history = []
        self._output_history = []
        self._error_history = []
        self._forward_map = defaultdict(list)
        self._backward_map = defaultdict(list)
        self._forward_error_map = defaultdict(list)
        self._backward_error_map = defaultdict(list)

    def __call__(self, input_value, update=True):
        self._input_history.append(input_value)
        try:
            output_value = self.fn(input_value)
            if update:
                self._output_history.append(output_value)
                self._forward_map[input_value].append(output_value)
                self._backward_map[output_value].append(input_value)
            return output_value
        except Exception as exc:
            exception = ExceptionType(exc, cause = input_value)
            if update:
                self._error_history.append(exception)
                self._forward_error_map[input_value].append(exception)
                self._backward_error_map[exception].append(input_value)
            return exception

    def map(self, values):
        return [self(value) for value in values]
        # return [{'in':value, 'out':self(value)} for value in values]

    @property
    def prob_error(self):
        num_outputs = len(self.output_history)
        num_errors  = len(self.error_history)
        num_total   = num_outputs + num_errors
        return num_errors / num_total

    @property
    def prob_success(self):
        num_outputs = len(self.output_history)
        num_errors  = len(self.error_history)
        num_total   = num_outputs + num_errors
        return num_outputs / num_total

    def prob_output_value(self, value):
        num_value = len(self.backward_map[value])
        num_total = len(self.output_history)
        return num_value / num_total

    def odds_ratio_bool(self, output_value, N):
        assert self.type == bool
        p_of_D = (self.prob_output_value(output_value))**N
        return 1/p_of_D

    @property
    def input_history(self): return self._input_history

    @property
    def output_history(self): return self._output_history

    @property
    def error_history(self): return self._error_history

    @property
    def forward_map(self): return dict(self._forward_map)

    @property
    def backward_map(self): return dict(self._backward_map)

    @property
    def forward_error_map(self): return dict(self._forward_error_map)

    @property
    def backward_error_map(self): return dict(self._backward_error_map)

    def __repr__(self):
        cls_name = self.__class__.__name__
        return f"{cls_name}({self.name})"



class Parser:

    def __init__(self):

        set_of_chars    = lambda s: frozenset(str(s))
        num_characters  = lambda s: len(set(str(s)))
        left_character  = lambda s: str(s)[0]
        right_character = lambda s: str(s)[-1]

        is_even         = lambda n: (n % 2) == 0
        is_odd          = lambda n: (n % 2) == 1


        _primes = set([
            2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41,
            43, 47, 53, 59, 61, 67, 71, 73, 79, 83, 89, 97,
        ])
        is_prime        = lambda n: n in _primes

        def weak_length(n):
            try: return len(n)
            except: return len(str(n))

        self._adjectives = (

            Adjective(len, name='length', type=int),
            Adjective(weak_length, name='weak_length', type=int),
            Adjective(list, name='characters', type=list),
            Adjective(set_of_chars, name='set_of_characters', type=frozenset),
            Adjective(Counter, name='counts_of_characters', type=dict),
            Adjective(num_characters, name='num_characters', type=int),
            Adjective(left_character, name='left_character', type=str),
            Adjective(right_character, name='right_character', type=str),

            Adjective(int, name='int_value', type=int),
            Adjective(float, name='float_value', type=float),

            Adjective(is_even, name='is_even', type=bool),
            Adjective(is_odd, name='is_odd', type=bool),
            Adjective(is_prime, name='is_prime', type=bool),

            *self._get_power_of_n_adjectives(bases = (2, 3, 10)),
            *self._get_multiple_of_n_adjectives(bases = range(2, 13)),
        )

    @property
    def adjectives(self):
        return self._adjectives

    def get_adjective(self, name):
        amap = {a.name : a for a in self.adjectives}
        return amap.get(name)

    @property
    def name(self):
        return self.__class__.__name__

    @property
    def types(self):
        return set(adjective.type for adjective in self.adjectives)

    def parse(self, value):
        return {a.name : a(value) for a in self.adjectives}

    def parse_many(self, values, only_boolean=False):
        adjectives = self.adjectives
        if only_boolean:
            adjectives = [a for a in adjectives if a.type == bool]
        return {a.name : a.map(values) for a in adjectives}

    def _get_power_of_n_adjectives(self, bases):

        def get_power_of_n_fn(base):

            def power_of_n(value):
                base_b_log = math.log(value) / math.log(base)
                non_integer_component = base_b_log % 1
                if non_integer_component == 0:
                    return True
                else:
                    if abs(non_integer_component) < 1e-8:
                        print(f"Warning: returning false for non-integer "
                              f"component {non_integer_component}.")
                    return False
            power_of_n.__name__ = f'power_of_{base}'
            return power_of_n

        power_of_adjectives = []
        for n in bases:
            fn = get_power_of_n_fn(n)
            name = f'power_of_{n}'
            type = bool
            adjective = Adjective(fn, name=name, type=type)
            power_of_adjectives.append(adjective)
        return power_of_adjectives


    def _get_multiple_of_n_adjectives(self, bases):

        def get_multiple_of_n_fn(base):
            def multiple_of_n(value):
                if value % base == 0:
                    return True
                else:
                    return False
            multiple_of_n.__name__ = f'multiple_of_{base}'
            return multiple_of_n

        multiple_of_adjectives = []
        for n in bases:
            fn = get_multiple_of_n_fn(n)
            name = f'multiple_of_{n}'
            type = bool
            adjective = Adjective(fn, name=name, type=type)
            multiple_of_adjectives.append(adjective)
        return multiple_of_adjectives


parser = Parser()

# train... kinda
for n in range(2000):
    k = random.randrange(1, 101)
    parser.parse(k)
    print(f"{n:05d}: Experiencing value {k}")

inputs  = [64, 16, 2, 8, 22, 88, 66, 44]
outputs = parser.parse_many(inputs)

# measure historical "true" probabilities for boolean adjectives.
for adjective in parser.adjectives:
    if adjective.type == bool:
        prob_output_true = adjective.prob_output_value(True)
        print(f"{adjective} has been True {prob_output_true} of the time.")

hypotheses = parser.parse_many(inputs, only_boolean=True)

# TODO:
# 
# 1. Reduce the boolean adjectives ("hypotheses") outputs to a
# list of closed intervals that specify where the hypotheses apply.

# 2. Then assign each input datum to the hypothesis that best explains it,
# taking into account the odds ratio and the (yet to be specified) prior.

