#!/usr/bin/env python3

"""
    Examples:

    * colors.blue

    * colors.blue("This and that")

    * len("This and that")

    * len(colors.blue("This and that"))

    * colors.blue.back("This and that")

    * colors.blue.fore("This and that")

    * colors.blue.thin("This and that")

    * colors.blue.bold("This and that")

"""

import re
import sys
import enum


class cstr(str):

    _FIELDS = ['_len', '_repr']

    def __new__(cls, arg, **kwds):
        self = str.__new__(cls, arg).set(**kwds)
        return self

    def set(self, **kwds):
        for key, val in kwds.items():
            _key = f"_{key}"
            if _key not in self._FIELDS:
                raise AttributeError(f"Cannot set attribute {key} on object {self}")
            setattr(self, _key, val)
        return self

    def __len__(self):
        try:
            return self._len
        except AttributeError:
            return self

    def __repr__(self):
        try:
            return self._repr
        except AttributeError:
            return self

    def __add__(self, other):
        return cstr(str.__add__(self, other))

    def __radd__(self, other):
        return cstr(str.__add__(self, other))

end = cstr("\033[00m").set(len=0)

default_boldness = 'bold'
default_position = 'fore'

def set_boldness(arg):
    if arg not in ('bold', 'thin'):
        raise ValueError(arg)
    global default_boldness
    default_boldness = arg
    return default_boldness

# index 3
class Lightness:

    INDEX = 3

    thin = '0'
    bold = '1'

class Positions:

    INDEX = 5

    fore = '3'
    back = '4'


class color(cstr):

    def __new__(cls, arg, name):
        self = super().__new__(cls, arg)
        self._ansi = arg
        self._name = re.sub('bold_|thin_|fore_|back_', '', name)

        boldness = re.search('bold|thin', name)
        self._boldness = boldness.group() if boldness else default_boldness

        position = re.search('fore|back', name)
        self._position = position.group() if position else default_position
        self._len = 0
        return self

    def _colored_name(self):
        return cstr(self._name, repr=f"{self._ansi}{self._name}{end}")

    def __repr__(self):
        return repr(self._colored_name())

    def __call__(self, arg=''):
        result = cstr(f"{self}{arg}{end}").set(len=len(f"{arg}"))
        return result

    @property
    def back(self):
        chars = list(self._ansi)
        chars[Positions.INDEX] = Positions.back
        string = ''.join(chars)
        return color(string, name=f"back_{self._name}")

    @property
    def fore(self):
        chars = list(self._ansi)
        chars[Positions.INDEX] = Positions.fore
        string = ''.join(chars)
        return color(string, name=f"fore_{self._name}")

    @property
    def bold(self):
        chars = list(self._ansi)
        chars[Lightness.INDEX] = Lightness.bold
        string = ''.join(chars)
        return color(string, name=f"bold_{self._name}")

    @property
    def thin(self):
        chars = list(self._ansi)
        chars[Lightness.INDEX] = Lightness.thin
        string = ''.join(chars)
        return color(string, name=f"thin_{self._name}")

    def is_bold(self):
        idx = int(self[3])
        return idx == Lightness.bold

    def is_thin(self):
        idx = int(self[3])
        return idx == Lightness.thin

# TODO: The color constructor shouldn't need a name.
# We should be able to infer the name, the fore/back,
# and the boldness all from the ansi string passed in,
# and we should construct the full space at module init
# time.

ansi_colors = dict(
    black        = "\033[01;30m",
    red          = "\033[01;31m",
    green        = "\033[01;32m",
    yellow       = "\033[01;33m",
    blue         = "\033[01;34m",
    purple       = "\033[01;35m",
    cyan         = "\033[01;36m",
    gray         = "\033[01;37m",
    white        = "\033[01;39m",
)

colors = {}

for k, v in list(ansi_colors.items()):
    c = color(v, name=k)
    lk = f"bold_{k}"
    dk = f"thin_{k}"
    colors[k] = c
    colors[lk] = c.bold
    colors[dk] = c.thin
    ansi_colors[lk] = str(colors[lk])
    ansi_colors[dk] = str(colors[dk])

self = sys.modules[__name__]

for k, c in colors.items():
    setattr(self, k, c)

del k, v, c
del lk, dk
del self

__all__ = [
    *[k for k in colors],
    'color',
    'colors',
    'ansi_colors',
]
