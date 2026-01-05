#!/usr/bin/env python3

class self_as_object:
    """ a context manager that allows referring to self
        receives in __init__ to refer to self as an
        unbound name. """

    def __init__(self, obj):
        self.obj = obj

    def __enter__(self, *args, **kwargs):
        if 'self' in globals():
            self.saved = globals()['self']
            self.restore = True
        else:
            self.restore = False
        globals()['self'] = self.obj
        return None

    def __exit__(self, *args, **kwargs):
        if self.restore:
            globals()['self'] = self.saved
        else:
            del globals()['self']


def selfie(f):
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

        # allow referring to args and kwargs as attributes
        F.args = args
        F.kwargs = kwargs

        # allow referring to self as an unbound name
        with self_as_object(F):
            return f(*args, **kwargs)
    return F


try:
    self
except NameError:
    pass
else:
    raise Exception("Accessing self outside of context manager did not fail.")


with self_as_object(41):
    print(self + 1)

with self_as_object('yo mama'):
    print(f"{self} so fat")

try:
    self
except NameError:
    pass
else:
    raise Exception("Accessing self outside of context manager did not fail.")


@selfie
def f(**kwargs):
    return 'secret' in self.kwargs


@selfie
def my_function(firstname='John', lastname='Smith', fullname='John Smith'):
    if 'fullname' in self.kwargs:
        assert 'firstname' not in self.kwargs and 'lastname' not in self.kwargs
        firstname, lastname = fullname.split()
    if 'firstname' in self.kwargs:
        assert 'lastname' in self.kwargs
    if 'lastname' in self.kwargs:
        assert 'firstname' in self.kwargs
    return (firstname, lastname)

