#!/usr/bin/env python3

import sys
import itertools

translation = {
    '1': '!',
    '2': '@',
    '3': '#',
    '4': '$',
    '5': '%',
    '6': '^',
    '7': '&',
    '8': '*',
    '9': '(',
    '0': ')',
    '+': '十',
    '=': '二',
}

translation = {
    '1': '意',
    '2': '耳',
    '3': '伞',
    '4': '食',
    '5': '乌',
    '6': '榴',
    '7': '器',
    '8': '爸',
    '9': '酒',
    '0': '灵',
    '+': '家',
    '=': '师',
}

for n,m in itertools.product(range(100), range(100)):
    string = ''.join([translation[c] for c in f"{n}+{m}={n+m}"])
    try:
        print(string)
    except:
        sys.exit(0)
