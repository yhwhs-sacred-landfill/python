#!/usr/bin/env python3

__all__ = [
    #'execfile',
    'reload',
    'reloadstar',
]

import sys
import textwrap

#def execfile(path, locals=None, globals=None):
#    frame = sys._getframe(1)
#    if locals is None:
#        locals = frame.f_locals
#    if globals is None:
#        globals = frame.f_globals
#    source = open(path).read()
#    exec(source, locals, globals)

def reload(module_name='alpha', star=False, level=1):
    # get module and submodule names
    names = [k for k in sys.modules if k.startswith(module_name)]
    for name in names:
        sys.modules.pop(name)
    frame = sys._getframe(level)
    source_import = textwrap.dedent(f"""
    import {module_name}
    """)
    source_import_star = textwrap.dedent(f"""
    from {module_name} import *
    """)
    if star:
        source = '\n'.join([source_import, source_import_star])
    else:
        source = source_import
    exec(source, frame.f_locals, frame.f_globals)

def reloadstar(module_name='alpha', level=2):
    reload(module_name=module_name, star=True, level=level)
