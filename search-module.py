# modules.py

__all__ = (
    'search_module',
)

import types

def search_module(module, term, max_depth = 10, depth = 1):

    """
        Searches a module's submodules, method names, and function
        docstrings for the given term.
    """

    if depth >= max_depth: return []

    results = []

    for key in dir(module):

        if key.startswith('__'): continue

        value = getattr(module, key)

        # search submodules recursively
        if isinstance(value, types.ModuleType) and not key.startswith('_'):
            results += search_module(
                value,
                term,
                max_depth = max_depth,
                depth = depth + 1,
            )

        # search attribute names
        if term.lower() in key.lower():
            results += [f"{module.__name__}.{key}"]

        # search the docstrings of callable attributes
        if callable(value):
            doc = value.__doc__
            if isinstance(doc, str) and term in doc.lower():
                results += [f"{module.__name__}.{key}"]

    results = sorted(set(results))
    return results

