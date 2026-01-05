#!/usr/bin/python3

import os
import re
import math
import random

from abc import abstractmethod
from abc import abstractproperty

from operator import add
from operator import mul

from functools import lru_cache
from functools import reduce

from collections import Counter
from collections import defaultdict

from dataclasses import dataclass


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


    def odds_ratio(self, x):

        if not self(x):
            return None # this adjective cannot explain the data point

        # p(D|I)
        falses = self.backward_map.get(False, [])
        trues  = self.backward_map.get(True, [])

        num_falses = len(falses)
        num_trues  = len(trues)
        num_total  = num_trues+num_falses

        p_d         = num_trues/num_total
        p_d_given_h = 1.0

        ratio = p_d_given_h/p_d

        return ratio


    def odds_ratio_multi(self, xs):
        ratios = [self.odds_ratio(x) for x in xs]
        if None in ratios:
            return None
        else:
            return reduce(mul, ratios)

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


_primes = set([
    2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41,
    43, 47, 53, 59, 61, 67, 71, 73, 79, 83, 89, 97,
])


class Parser:

    def __init__(self):

        num_characters  = lambda s: len(set(str(s)))
        weak_length     = lambda s: len(str(s))

        is_even         = lambda n: (n % 2) == 0
        is_odd          = lambda n: (n % 2) == 1
        is_prime        = lambda n: n in _primes

        self._adjectives = (

            Adjective(is_even, name='is_even', type=bool),
            Adjective(is_odd, name='is_odd', type=bool),
            Adjective(is_prime, name='is_prime', type=bool),

            *self._get_power_of_n_adjectives(bases = (2, 3, 10)),
            *self._get_multiple_of_n_adjectives(bases = range(2, 13)),
            *self._get_range_adjectives(0, 100),
            *self._get_identity_adjectives(0, 100),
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


    def _get_range_adjectives(self, a, b, k=2):

        def get_range_fn(a, b):
            def in_range(x):
                if a <= x <=b:
                    return True
                else:
                    return False
            in_range.__name__ = f'in_range_{a}_{b}'
            return in_range

        range_adjectives = []
        for left in range(a, b+1-k):
            for right in range(left+k, b+1):
                fn = get_range_fn(left, right)
                name = f'in_range_{left}_{right}'
                type = bool
                adjective = Adjective(fn, name=name, type=type)
                range_adjectives.append(adjective)
        return range_adjectives


    def _get_identity_adjectives(self, a, b):

        def get_identity_fn(a):
            def is_value(x):
                if x == a:
                    return True
                else:
                    return False
            is_value.__name__ = f'is_value_{a}'
            return is_value

        identity_adjectives = []
        for value in range(a, b+1):
            fn = get_identity_fn(value)
            name = f'is_value_{value}'
            type = bool
            adjective = Adjective(fn, name=name, type=type)
            identity_adjectives.append(adjective)
        return identity_adjectives


class Series:

    def __init__(self, series, parser):
        self.series = series
        self.parser = parser

    def get_candidates_for_slice(self, i=None, j=None):
        I = i
        J = j+1 if j is not None else j
        slice = self.series[I:J]
        adjectives = self.parser.adjectives
        candidates = {
            adjective.name : adjective.odds_ratio_multi(slice)
            for adjective in adjectives
        }
        candidates = {k:v for k,v in candidates.items() if v is not None}
        return candidates

    def get_ranks_for_slice(self, i=None, j=None):
        candidates = self.get_candidates_for_slice(i, j)
        ranks = sorted(
            candidates.items(), key = lambda pair: pair[1], reverse = True
        )
        return ranks

    def __repr__(self):
        cls_name = self.__class__.__name__
        return f"{cls_name}({self.series})"

    def __len__(self):
        return len(self.series)

parser = Parser()

# train... kinda
for n in range(0, 1000):
    k = random.randrange(0, 101)
    parser.parse(k)
    print(f"{n:05d}: Experiencing value {k}")

inputs  = [64, 16, 2, 8, 22, 88, 66, 44]
# inputs  = [int(np.random.uniform(36, 42)) for n in range(10)]
# inputs  = [72 for n in range(10)]
# inputs  = [64, 16, 2, 8, 79, 19, 29, 97]

series = Series(inputs, parser)


@dataclass
class Hypothesis:
    name: str
    odds_ratio: float
    start: int
    end: int


a = 0
b = len(series)-1

# one-hypothesis theory
name, odds_ratio = series.get_ranks_for_slice(a, b)[0]
one_hypothesis_theory = Hypothesis(name, odds_ratio, start=a, end=b)

# two-hypothesis theories
two_hypothesis_theories = {}
for k in range(a, b):
    ranks_1 = series.get_ranks_for_slice(a, k)
    ranks_2 = series.get_ranks_for_slice(k+1, b)
    name_1, odds_ratio_1 = ranks_1[0]
    name_2, odds_ratio_2 = ranks_2[0]
    hypothesis_1 = Hypothesis(name_1, odds_ratio_1, start=a, end=k)
    hypothesis_2 = Hypothesis(name_2, odds_ratio_2, start=k+1, end=b)

    pair = (hypothesis_1, hypothesis_2)
    combined_score_without_mdl = reduce(mul, (hyp.odds_ratio for hyp in pair))

    two_hypothesis_theories[k] = (combined_score_without_mdl, pair)

ranks = sorted(two_hypothesis_theories.values(), reverse = True)
two_hypothesis_theory = ranks[0]

print(f"=====================")
print(f"One Hypothesis Theory")
print(f"=====================")
print(one_hypothesis_theory)
print('\n')

print(f"=======================")
print(f"Two Hypothesis Theories")
print(f"=======================")
combined_score_without_mdl, hypotheses = two_hypothesis_theory
hypothesis_1, hypothesis_2 = hypotheses
print(hypothesis_1)
print(hypothesis_2)
print('\n')
print(f"combined_score_without_mdl: {combined_score_without_mdl}")
print('\n')

# TODO
# Now we need to do some MDL to compare the one hypothesis theory and its
# resulting odds ratio (with prior) to a two hypothesis theory that specifies
# (a) its two hypotheses, incurring bits for each, and
# (b) the location of the switch point.

