#!/usr/bin/env python3

print('compiling one.py')

LOGGER = __import__('logging').getLogger(__package__)

def f1(denom=1):
    LOGGER.info("In f1, here's some info.")
    LOGGER.debug("In f1, here's some debugging.")
    try:
        1/denom
    except Exception as e:
        LOGGER.error(f"In f1, exception occurred: {e}")

