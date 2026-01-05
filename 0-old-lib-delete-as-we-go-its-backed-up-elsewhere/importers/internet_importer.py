#!/usr/bin/env python3

"""
    An API for everything on the internet.
"""

import os
import re
import sys
import bs4
import types
import requests
import importlib
import webbrowser

DEFAULT_BROWSER = None

browsers = [
    'brave-beta',
    'google-chrome-beta',
]

class InternetModule(types.ModuleType):

    def __repr__(self):
        return f"<module {self.__name__!r} from {self.__file__!r}>"

    def to_url(self, *args, **kwds):
        path = '/'.join(args)
        query = ('?' + '&'.join(f"{k}={v}" for k,v in kwds.items())) if kwds else ''
        suffix = f"/{path}{query}" if (args or kwds) else ''
        url = f"{self.__file__}{suffix}"
        return url

    def open(self, *args, incognito=False, browser=None, **kwds):
        url = self.to_url(*args, **kwds)

        if incognito:
            args = ['--incognito', '%s']
        else:
            args = ['%s']

        for cmd in [browser, DEFAULT_BROWSER, *browsers]:
            if not cmd: continue
            try: return webbrowser.GenericBrowser([cmd]+args).open(url)
            except: pass
        else:
            raise RuntimeError("Couldn't find any browsers.")

    def __getattr__(self, attr):
        if not attr.startswith('_'):
            name = f"{self.__name__}.{attr}"
            return importlib.import_module(name)
        else:
            return super().__getattr__(attr)


class InternetImporter:

    tlds = ['com', 'org', 'net', 'io']

    @classmethod
    def is_abstract(cls, fullname):
        tld_regex = '|'.join(cls.tlds)
        if re.match(f'^internet({tld_regex})?$', fullname):
            return True
        elif fullname in {'internet.com', 'internet.org'}:
            return True
        return False

    @classmethod
    def to_domain_name(cls, fullname):
        subname = re.sub("^internet[.]", "", fullname)
        domain = list(reversed(subname.split('.')))
        domain_name = '.'.join(domain)
        return f"https://{domain_name}"

    @classmethod
    def find_spec(cls, fullname, path=None, target=None):
        if not fullname.startswith('internet'):
            return None
        #print(f'find_spec: fullname={fullname!r}, path={path!r}, target={target!r}')

        if cls.is_abstract(fullname):
            origin = fullname
        else:
            origin = cls.to_domain_name(fullname)

        kwds = dict(loader_state=None, is_package=None)
        spec = importlib.machinery.ModuleSpec(
            name=fullname,
            loader=cls,
            origin=origin,
            **kwds,
        )
        return spec

    find_module = find_spec

    @classmethod
    def create_module(cls, spec):
        """ return None to use the default module creation semantics. """
        #print(f"create_module: spec={spec}.")
        module = InternetModule(spec.name)
        return module

    @classmethod
    def exec_module(cls, module):
        spec = module.__spec__
        name = module.__name__
        origin = spec.origin
        module.__file__ = origin
        #print("exec_module:", module, origin, name)
        if cls.is_abstract(module.__name__):
            pieces = module.__name__.split('.')
            Pieces = [piece.capitalize() for piece in pieces]
            serious_business_module_name = ' Dot '.join(Pieces)
            module.__file__ = f'The Mother Fucking {serious_business_module_name}'
        else:
            page = cls.get_page(origin)
            soup = bs4.BeautifulSoup(page, 'html.parser')
            module.page = page
            module.soup = soup
            module.open = module.open

        module.__name__ = name
        module.__package__ = name
        module.__path__ = []
        sys.modules[name] = module

    @classmethod
    def get_page(cls, origin):
        request = requests.get(origin)
        request.encoding = request.apparent_encoding
        for encoding in ('ISO-8859-1', 'utf-8'):
            try:
                page = request.content.decode(encoding)
                break
            except:
                continue
        else:
            raise ImportError(f"All decodings failed for {origin}")
        return page

    @classmethod
    def install(cls):
        if cls not in sys.meta_path:
            sys.meta_path.append(cls)
        else:
            index = sys.meta_path.index(cls)
            sys.meta_path[index] = cls
        return cls


def install():
    InternetImporter.install()


def example():
    import internet
    import internet.com
    from internet.com import google
    from internet.org import wikipedia

    google.open()
    wikipedia.open()
    wikipedia.open("wiki/Zimbabwe")
    wikipedia.open("wiki", "Python")

    from internet.com import pornhub
    pornhub.open(incognito=True)

__all__ = [
    'InternetModule',
    'InternetImporter',
]

