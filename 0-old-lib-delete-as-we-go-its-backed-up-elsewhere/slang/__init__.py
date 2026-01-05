from .bitops import *
from .classes import *
from .code import *
from .contexts import *
from .decorators import *
from .dicts import *
from .functions import *   # working on an alternative
from .generators import *
from .imports import *
from .log import *
from .glibc import *
from .memory import *
from .modules import *
from .network import *
from .objects import *
from .plots import *
from .queues import *
from .strings import *

def get_all():
    """ Don't pull submodule names into the package's __all__. """
    __all__ = []

    import os
    for file in os.listdir(os.path.dirname(__file__)):
        if 'bitops' in file:
            continue
        if file.startswith('_') or not file.endswith('.py'):
            continue
        modname, ext = os.path.splitext(file)
        module = globals()[modname]
        __all__ += getattr(module, '__all__', list(module.__dict__.keys()))

    return tuple(__all__)

__all__ = get_all()

del get_all
