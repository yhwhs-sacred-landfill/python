#!/usr/bin/env python3

__all__ = [
    'before',
    'after',
    'introspectcall',
    'broadcast',
]

import functools

def after(hook, *hookargs, **hookkwds):
    def decorator(f):
        @functools.wraps(f)
        def F(*args, **kwargs):
            result = f(*args, **kwargs)
            return hook(result, *hookargs, **hookkwds)
        return F
    return decorator


def before(hook, *hookargs, **hookkwds):
    def decorator(f):
        @functools.wraps(f)
        def F(*args, **kwds):
            args, kwds = hook(*args, **kwds)
            return f(*args, **kwds)
        return F
    return decorator


def introspectcall(f):
    """
        Allow a function whose signature is not (*args, **kwargs)
        to introspect the positional and keyword arguments with
        which it was called.

        For example, this might be used in order to tell whether or
        not the user has passed a keyword argument with a value that
        happens also to be its default value, but which should not
        be passed in combination with some other value.

        i.e., this allows us to combine the nice pieces of both
        (1) having a function signature with defaults, and
        (2) telling the user that we can't give them what they asked for
            without even having to look at the value they passed.
    """
    from functools import wraps
    @wraps(f)
    def F(*args, **kwargs):
        import inspect
        s = inspect.signature(f)
        ba = s.bind(*args, **kwds)
        print(ba)
        # TODO: use f.__defaults__ and f.__kwdefaults__
        # if ba doesn't work
        #
        # allow referring to args and kwargs as attributes
        F.args = args
        F.kwargs = kwargs
        return f(*args, **kwargs)
    return F


def broadcast(func):
    """ takes a function, and returns a new function with
        optional broadcasting across the first argument.
    """
    import functools
    @functools.wraps(func)
    def wrapper(it, *args, **kwds):
        if isinstance(it, (list, tuple, set)):
            return {i: func(i, *args, **kwds) for i in it}
        else:
            return func(it, *args, **kwds)
    return wrapper

