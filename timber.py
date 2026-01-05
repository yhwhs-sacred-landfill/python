#!/usr/bin/env python3

"""
    I'm a lumberjack,
    and I'm ok.
    I sleep all night
    and I work all day.

    -A pythonic logger
"""

import os
import logging

class Logger:

    FORMAT = '%(asctime)s.%(msecs)03d:%(name)s:%(funcName)s:%(levelname)s:%(message)s'
    DATEFMT = '%Y-%m-%d_%H:%M:%S'

    @classmethod
    def simple(cls, name, level='debug'):

        logging.basicConfig(
            # filename = '/path/to/log/file/if/desired'
            level = getattr(logging, level.upper()),
            format = cls.FORMAT,
            datefmt = '%Y-%m-%d_%H:%M:%S',
        )

        logger = logging.getLogger(name)

        return logger

    def __new__(cls, name, level='debug', format=None, datefmt=None, file=None):

        logger = logging.getLogger(name)

        # create logger
        level = getattr(logging, level.upper())
        logger.setLevel(level)

        # create formatter
        format = format or cls.FORMAT
        datefmt = datefmt or cls.DATEFMT
        formatter = logging.Formatter(format, datefmt)

        import threading
        stream = threading.main_thread()._stderr
        # stream = sys.stderr

        # set the config on a stream handler
        sh = logging.StreamHandler(stream)
        sh.setLevel(level)
        sh.setFormatter(formatter)
        logger.addHandler(sh)

        # set the config on a file handler (and set level to debug)
        if file is not None:
            # resolve non-absolute paths relative to user's home
            if not os.path.isabs(file):
                home = os.getenv('HOME')
                file = os.path.join(home, 'logs', file)
                os.makedirs(os.path.dirname(file), exist_ok=True)
            fh = logging.FileHandler(file)
            fh.setLevel(logging.DEBUG)
            fh.setFormatter(formatter)
            logger.addHandler(fh)

        return logger
