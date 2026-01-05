#!/usr/bin/env python3

print('Entering __init__')

import logging

from .log import init_logger
init_logger(__name__)
del init_logger

LOGGER = logging.getLogger(__name__)

def verbosity(level):
    log_level = getattr(logging, level.upper())
    LOGGER.setLevel(log_level)

from .one import *
from .two import *

print('Exiting __init__')
