#!/usr/bin/env python3

def init_logger(logfile=None):

    import logging

    if logfile is None:
        logfile = f'{__package__}.log'

    logger = logging.getLogger(__package__)

    FORMAT_STRING = f'%(asctime)s - %(filename)s - %(levelname)s - %(message)s'
    formatter = logging.Formatter(FORMAT_STRING)

    sh = logging.StreamHandler()
    sh.setLevel(logging.DEBUG)
    sh.setFormatter(formatter)
    logger.addHandler(sh)

    fh = logging.FileHandler(logfile)
    fh.setLevel(logging.DEBUG)
    fh.setFormatter(formatter)

    logger.addHandler(sh)
    logger.addHandler(fh)
    return logger

