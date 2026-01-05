#!/usr/bin/env python3

__all__ = [
    'random_string',
    'base64encode',
    'base64decode',
]

import string
import random


def random_string(length=30, chars=string.ascii_lowercase):
    chars = random.choices(chars, k=length)
    return ''.join(chars)


def base64encode(s, encoding="utf-8"):
    """ Base64 encode the argument.
        Returns the result as a string if passed a string.
        Returns the result as a bytes if passed bytes.
    """
    import base64

    if isinstance(s, str):
        encoded = s.encode(encoding)
        bytestr = base64.encodebytes(encoded)
        decoded = bytestr.decode(encoding)
        return decoded.strip()
    elif isinstance(s, bytes):
        return base64.encodebytes(s).strip()
    else:
        raise TypeError(f"Unknown input type: {type(s)}")


def base64decode(s, encoding="utf-8"):
    """ Base64 decode the argument.
        Returns the result as a string if passed a string.
        Returns the result as a bytes if passed bytes.
    """
    import base64

    if isinstance(s, str):
        encoded = s.encode(encoding)
        bytestr = base64.decodebytes(encoded)
        decoded = bytestr.decode(encoding)
        return decoded.strip()
    elif isinstance(s, bytes):
        return base64.decodebytes(s).strip()
    else:
        raise TypeError(f"Unknown input type: {type(s)}")

