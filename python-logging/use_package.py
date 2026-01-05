#!/usr/bin/env python3

import types
import logging
import importlib


class Patched:

    def __init__(self, arg, evil_print=None, filename='/dev/null', verbose=True):

        self.verbose = verbose
        self.filename = filename

        if isinstance(arg, str):
            self.module_name = arg
            self.module = importlib.import_module(module_name)
        elif isinstance(arg, types.ModuleType):
            self.module_name = arg.__spec__.name
            self.module = arg
        else:
            raise TypeError(f"Don't know how to handle type:", type(arg))

        self.good_print = __builtins__.print
        if evil_print is None:
            self.evil_print = self.get_logger()
        else:
            self.evil_print = evil_print

    def get_logger(self):
        # create logger with 'spam_application'
        logger = logging.getLogger(__name__)
        logger.setLevel(logging.DEBUG)
        # create file handler which logs even debug messages
        fh = logging.FileHandler(self.filename)
        fh.setLevel(logging.DEBUG)
        # create console handler with a higher log level
        ch = logging.StreamHandler()
        ch.setLevel(logging.DEBUG)
        # create formatter and add it to the handlers
        formatter = logging.Formatter('%(asctime)s - %(filename)s - %(levelname)s - %(message)s')
        fh.setFormatter(formatter)
        ch.setFormatter(formatter)
        # add the handlers to the logger
        logger.addHandler(fh)
        logger.addHandler(ch)

        def log_function(*args, **kwargs):
            try: kwargs['end']
            except: pass
            logger.debug(*args, **kwargs)

        def log_function_simple(*args, **kwargs):
            print(f"Entering new log function")
            print(*args, **kwargs)
            print(f"Exiting new log function")

        return log_function


    def _install_patch_simple(self, module):
        if self.verbose:
            module_name = module.__spec__.name
            print(f"applying monkeypatched print function in {module_name}")
        module.print = self.evil_print

    def _install_patch_recursive(self, module):
        self._install_patch_simple(module)
        for key, value in vars(module).items():
            if isinstance(value, types.ModuleType):
                self._install_patch_recursive(value)

    def install(self):
        self._install_patch_recursive(self.module)


import package
package.f1()
patch = Patched(package)
patch.install()
package.f1()
