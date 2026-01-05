#!/usr/bin/env python3

import graphlib
import itertools
from collections import defaultdict


def gt(a, b):
    try:
        return a > b
    except:
        return False


def lt(a, b):
    try:
        return a < b
    except:
        return False


def eq(a, b):
    try:
        return a == b
    except:
        return False


def ge(a, b):
    return gt(a, b) or eq(a, b)


def le(a, b):
    return lt(a, b) or eq(a, b)


def _poset_to_topological_sorter(poset):
    graph = defaultdict(set)
    for t1, t2 in itertools.product(poset, poset):
        if t1 is t2:
            continue
        if ge(t1, t2):
            graph[t1].add(t2)
        if le(t1, t2):
            graph[t2].add(t1)

    topsort = graphlib.TopologicalSorter(graph)
    return topsort


def _topsort_to_groups(topsort):
    topsort.prepare()
    node_groups = []
    while topsort.is_active():
        node_group = topsort.get_ready()
        node_groups.append(list(node_group))
        topsort.done(*node_group)
    return node_groups


def _groups_to_levels(node_groups):
    levels = {}
    for n, level in enumerate(node_groups):
        for term in level:
            levels[term] = n
    return levels

def topological_order(poset, return_type=dict):
    """
        Given an iterable of objects with order and
        equality methods (e.g., __le__, __eq__, etc)
        but where those methods do *not* always
        return True for one of (<, >, ==), return
        a dictionary mapping input objects to
        levels in a topological sort.
    """
    topsort = _poset_to_topological_sorter(poset)
    node_groups = _topsort_to_groups(topsort)
    levels = _groups_to_levels(node_groups)
    return node_groups

__all__ = [
    'greater_than',
    'less_than',
    'equal',
    'topological_order',
]

def test():
    poset = ['a', 3, 6, 8, 'b', (1, 2), (1, 3)]
    toporder = topological_order(poset)
    assert toporder == [['a', 3, (1, 2)], ['b', 6, (1, 3)], [8]]

