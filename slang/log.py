#!/usr/bin/env python3

"""
    Using logging in multiple modules within a package:

    Multiple calls to logging.getLogger('someLogger')
    return a reference to the same logger object.

    This is true not only within the same module,
    but also across modules as long as it is in the
    same Python interpreter process. It is true for
    references to the same object; additionally,
    application code can define and configure a
    parent logger in one module and create (but not
    configure) a child logger in a separate module,
    and all logger calls to the child will pass up
    to the parent.

    From: https://docs.python.org/3/howto/logging-cookbook.html


    within submodules
    -----------------
    logger = logging.getLogger(__name__)
    logger.debug("Debug message")
    logger.info("Info message")
    logger.warning("Warning message")
    logger.error("Error message")
    logger.critical("Critical message")
"""

__all__ = [
    'setloglevel',
    'getlogger',
    'getallloggers',
]

import os
import sys
import logging


# defaults
LOG_FORMAT = '%(asctime)s:%(name)s:%(levelname)s:%(message)s'
LOG_LEVEL = logging.INFO
LOG_FILE = os.path.join(os.getenv('HOME'), '.jlib.log')


def getlogger(name, format=LOG_FORMAT, level=LOG_LEVEL, file=LOG_FILE):
    logger = logging.getLogger(name)
    logger = setconfig(logger, format, level, file)
    return logger


def setconfig(logger, format=LOG_FORMAT, level=LOG_LEVEL, file=LOG_FILE):

    # set log level
    logger.setLevel(level)

    # create formatter
    formatter = logging.Formatter(format)

    # create console handler and set level to debug
    sh = logging.StreamHandler(sys.__stderr__)
    sh.setLevel(level)
    sh.setFormatter(formatter)
    logger.addHandler(sh)

    # create file handler and set level to debug
    fh = logging.FileHandler(file)
    fh.setLevel(logging.DEBUG)
    fh.setFormatter(formatter)
    logger.addHandler(fh)
    return logger

def setloglevel(level, logger=None):
    """ DEBUG < INFO < WARNING < ERROR < CRITICAL """
    if logger is None:
        logger = root
    if isinstance(level, str):
        numlevel = getattr(logging, level.upper(), None)
        if numlevel is None:
            raise ValueError(f"Invalid log level: {level}")
        level = numlevel
    logger.setLevel(level)
    for handler in logger.handlers:
        if isinstance(handler, logging.FileHandler):
            # keep the log file at logging.DEBUG no matter what
            continue
        handler.setLevel(level)

root = getlogger(__package__)

def getallloggers():
    """ Get all loggers in the logging module's hierarchy. """
    return logging.root.manager.loggerDict


