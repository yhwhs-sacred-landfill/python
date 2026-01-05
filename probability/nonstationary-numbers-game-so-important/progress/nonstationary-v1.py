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


### TODO
# 1. Adjectives can now keep track of their historical outputs and inputs.
#    This lets us compute the historical probabilities for which each
#    adjective has returned a given value, or returned any value versus
#    raising an exception.


class ExceptionType(BaseException):

    def __init__(self, exc):
        self.type = exc.__class__.__name__
        self.args = exc.args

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

    def __repr__(self):
        return f"{self.type}({self.args[0]})"


class Adjective:

    def __init__(self, fn, name, type):
        self.fn = fn
        self.name = name
        self.type = type
        self.input_history = []
        self.output_history = []
        self.error_history = []
        self.error_map = defaultdict(list)
        self.forward_map = defaultdict(list)
        self.backward_map = defaultdict(list)

    def __call__(self, input_value):
        self.input_history.append(input_value)
        try:
            output_value = self.fn(input_value)
            self.output_history.append(output_value)
            self.forward_map[input_value].append(output_value)
            self.backward_map[output_value].append(input_value)
            return output_value
        except Exception as e:
            exc = ExceptionType(e)
            self.error_history.append(exc)
            self.error_map[input_value].append(exc)
            return exc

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

    def __repr__(self):
        cls_name = self.__class__.__name__
        return f"{cls_name}({self.name})"


class Parser:

    @abstractproperty
    def adjectives(self):
        pass

    @abstractmethod
    def parse(self, value):
        pass

    @abstractmethod
    def parse_many(self, values):
        pass

    @property
    def name(self):
        return self.__class__.__name__

    @property
    def types(self):
        return set(adjective.type for adjective in self.adjectives)

    @property
    def adjectives_map(self):
        return {a.name : a for a in self.adjectives}


class AsString(Parser):

    def __init__(self):
        self._adjectives = [
            Adjective(len, name='length', type=int),
            Adjective(list, name='characters', type=list),
            Adjective(set, name='set_of_characters', type=set),
            Adjective(Counter, name='counts_of_characters', type=dict),
            Adjective(lambda s: len(set(s)), name='num_characters', type=int),
            Adjective(lambda s: s[0], name='leftmost_character', type=str),
            Adjective(lambda s: s[-1], name='rightmost_character', type=str),
        ]

    @property
    def adjectives(self):
        return self._adjectives

    def parse(self, value):
        if isinstance(value, int):
            value = str(value)
        return {a.name : a(value) for a in self.adjectives}

    def parse_many(self, values):
        return {value : self.parse(value) for value in values}


class AsNumber(Parser):

    def __init__(self):

        power_of_adjectives = []
        for n in (2, 3, 10):
            fn = self._get_power_of_fn(n)
            name = f'power_of_{n}'
            type = bool
            adjective = Adjective(fn, name=name, type=type)
            power_of_adjectives.append(adjective)

        multiple_of_adjectives = []
        for n in range(2, 13):
            fn = self._get_multiple_of_fn(n)
            name = f'multiple_of_{n}'
            type = bool
            adjective = Adjective(fn, name=name, type=type)
            multiple_of_adjectives.append(adjective)

        self._adjectives = [
            Adjective(int, name='int_value', type=int),
            Adjective(float, name='float_value', type=float),
            Adjective(self._factors, name='factors', type=dict),
            *power_of_adjectives,
            *multiple_of_adjectives,
        ]

    @lru_cache(maxsize = 100)
    def _factors(self, value):
        output = os.popen(f"factor '{value}' 2>/dev/null").read().strip()
        match = re.match('.*: (.*)', output)
        group = match.group(1)
        str_prime_factors = group.split(' ')
        prime_factors = [*map(int, str_prime_factors)]
        counts = Counter(prime_factors)
        return counts

    def _get_power_of_fn(self, base):
        def power_of(value):
            base_b_log = math.log(value) / math.log(base)
            non_integer_component = base_b_log % 1
            if non_integer_component == 0:
                return True
            else:
                if abs(non_integer_component) < 1e-8:
                    print(f"Warning: returning false for non-integer "
                          f"component {non_integer_component}.")
                return False
        power_of.__name__ = f'power_of_{base}'
        return power_of


    def _get_multiple_of_fn(self, base):
        def multiple_of(value):
            if value % base == 0:
                return True
            else:
                return False
        multiple_of.__name__ = f'multiple_of_{base}'
        return multiple_of

    @property
    def adjectives(self):
        return self._adjectives

    def parse(self, value):
        return {a.name : a(value) for a in self.adjectives}

    def parse_many(self, values):
        return {value : self.parse(value) for value in values}


class Parsers(list):

    def __init__(self, *args):
        super().__init__(*args)

    @property
    def adjectives(self):
        return reduce(add, [parser.adjectives for parser in self])

    @property
    def adjectives_map(self):
        return {a.name : a for a in self.adjectives}

    def parse(self, value):
        return {parser.name : parser.parse(value) for parser in self}

    def parse_many(self, values):
        return {value : self.parse(value) for value in values}

    @property
    def types(self):
        parser_types = [parser.types for parser in self]
        return reduce(lambda a,b: a | b, parser_types)

parsers = Parsers([AsString(), AsNumber()])

# train... kinda
for n in range(2000):
    k = random.randrange(1, 101)
    parsers.parse(k)
    print(f"{n:05d}: Experiencing value {k}")

parsed = parsers.parse_many([64, 16, 2, 8, 4, 22, 55, 33, '5x', 'ax', 'sx'])


# measure historical "true" probabilities for boolean adjectives.
for parser in parsers:
    for adjective in parser.adjectives:
        if adjective.type == bool:
            prob_output_true = adjective.prob_output_value(True)
            print(f"{adjective} has been True {prob_output_true} of the time.")
        #else:
        #    print(f"{adjective} forward map is: {adjective.forward_map}")

