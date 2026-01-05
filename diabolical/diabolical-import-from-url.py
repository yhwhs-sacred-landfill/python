#!/usr/bin/env python3

def import_from_string(code, module=None, name='<module>'):
    import types
    if module is None:
        module = types.ModuleType(name)
    co_module = compile(code, __name__, 'exec')
    exec(co_module, module.__dict__)
    return module


def import_from_url(url, module=None, dedent=False, imports=()):
    """
        imports urls of the form:
        https://github.com/pdbpp/pdbpp/blob/5904792e/src/pdbpp.py#L97-L108
        as modules.
    """
    import re
    import types
    import textwrap
    import requests

    regex = "(https://github.com)/([^/]+)/([^/]+)/(blob)/([^/]+)/([^#]+)#L(\d+)-L(\d+)"

    match = re.match(regex, url)
    site, user, repo, blob, sha1, path, beginline, endline = match.groups()
    beginline, endline = map(int, (beginline, endline))

    raw_url = f'https://raw.githubusercontent.com/{user}/{repo}/{sha1}/{path}'

    content = requests.get(raw_url).content.decode()

    all_lines = content.splitlines()
    lines = all_lines[beginline-1 : endline] # line numbers are 1-indexed

    code = '\n'.join(lines)

    if dedent:
        code = textwrap.dedent(code)

    if module is None:
        module = types.ModuleType(url)

    for name in imports:
        exec(f'import {name}', module.__dict__) # fix up imports if requested

    co_module = compile(code, url, 'exec')
    exec(co_module, module.__dict__)
    return module


# pdb++
url = 'https://github.com/pdbpp/pdbpp/blob/5904792e/src/pdbpp.py#L97-L108'
module = import_from_url(url, imports=('os', 'types'))

module.import_from_stdlib('this')


url = 'https://github.com/pdbpp/pdbpp/blob/5904792e/src/pdbpp.py#L2215-L2216'
module = import_from_url(url, module=module)

module.set_tracex()


# collections.py
base_url='https://github.com/python/cpython/blob/master/Lib/collections/__init__.py'
chunks = ('L29-L92', 'L518-L956')
for chunk in chunks:
    url = f"{base_url}#{chunk}"
    module = import_from_url(url, module=module)

print(module.Counter(open(__file__).read().split()).most_common(5))


# os.py
module = import_from_string('import os.path as path', module=module)
module = import_from_string('mkdir = os.mkdir', module=module)
module = import_from_string('rmdir = os.rmdir', module=module)

url = 'https://github.com/python/cpython/blob/master/Lib/os.py#L200-L252'
module = import_from_url(url, module=module)

dirname = 'beep-boop'
module.makedirs(dirname)
assert module.path.isdir(dirname)
module.removedirs(dirname)
assert not module.path.isdir(dirname)


# antigravity.py
import_from_url('https://github.com/python/cpython/blob/master/Lib/antigravity.py#L2-L5')
