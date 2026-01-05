#!/usr/bin/env python3

__all__ = [
    'grep',
    'Grep',
    'grep_alternate', # works in cases where the others crash or loop infinitely.
]

import re


def grep(obj, regex, flags=re.I):

    """
        Recursively grep an object's attributes by matching their
        names against a regex, 
    """

    def search(value):
        return re.search(regex, str(value), flags=flags)

    func = Grep(key_filter=search, value_filter=search)
    result = func(obj)
    grep.func = func
    grep.exceptions = func.exceptions
    return result


class Grep:

    """
        Construct a callable that will recursively grep an object's
        attributes and their values, filtered by any three functions:
          * key_filter
          * value_filter
          * recurse_filter
    """

    def __init__(self,
                 key_filter = lambda k: True,
                 value_filter = lambda v: True,
                 recurse_filter = lambda k, v: True,
        ):

        self.key_filter = key_filter
        self.value_filter = value_filter
        self.recurse_filter = recurse_filter


    def __call__(self, obj, include_private=True, include_magic=False):

        seen = set()
        self.exceptions = {} # clear at the beginning of each call

        def do_grep(obj, prefix=''):

            matches = {}

            # avoid infinite loops when we have a reference cycle
            if id(obj) in seen:
                return matches
            else:
                seen.add(id(obj))

            for k in dir(obj):
                if re.match('__.*__', k) and not include_magic:
                    continue

                if (k.startswith('_') and not re.match('__.*__', k)) and not include_private:
                    continue

                try:
                    v = getattr(obj, k)
                except:
                    continue

                if self.key_filter(k) or self.value_filter(v):
                    # we have a match!
                    fullname = k if not prefix else f'{prefix}.{k}'
                    matches[fullname] = v

                if self.recurse_filter(k, v):
                    # recurse if we can
                    try:
                        matches.update(do_grep(v, prefix=fullname))
                    except Exception as e:
                        self.exceptions[k] = e

            return matches

        return do_grep(obj)



def grep_alternate(obj, regex, prefix=''):
    matches = {}
    if not prefix:
        try: prefix = obj.__name__
        except: pass
    dct = {k: getattr(obj, k) for k in dir(obj)}
    if hasattr(obj, '__dict__'):
        dct.update(vars(obj))
    for key, val in dct.items():
        if key.startswith('_'): continue
        fullname = f"{prefix}.{key}" if prefix else key
        if re.match(regex, key, flags=re.I):
            matches[fullname] = val
        if callable(val) or isinstance(val, type):
            try:
                matches.update(grep(val, regex, prefix=fullname))
            except:
                pass
    return matches

