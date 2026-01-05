#!/usr/bin/env python3

import logging

def make_logger():

    logger = logging.getLogger(__name__)
    logger.setLevel(logging.DEBUG)

    FORMAT_STRING = f'%(asctime)s - %(filename)s - %(levelname)s - %(message)s'
    formatter = logging.Formatter(FORMAT_STRING)

    sh = logging.StreamHandler()
    sh.setLevel(logging.DEBUG)
    sh.setFormatter(formatter)
    logger.addHandler(sh)

    fh = logging.FileHandler(f"{__name__}")
    fh.setLevel(logging.DEBUG)
    fh.setFormatter(formatter)

    logger.addHandler(sh)
    logger.addHandler(fh)
    return logger

logger = make_logger()
