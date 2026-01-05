#!/usr/bin/python3

import sys
import logging

logger = logging.getLogger(__name__)
logger.setLevel(logging.INFO)

# create a file handler
f_handler = logging.FileHandler('hello.log')
f_handler.setLevel(logging.INFO)

# create a stream handler
s_handler = logging.StreamHandler(sys.stdout)
s_handler.setLevel(logging.INFO)

# create a logging format
formatter = logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')
f_handler.setFormatter(formatter)
s_handler.setFormatter(formatter)

# add the handlers to the logger
logger.addHandler(s_handler)
logger.addHandler(f_handler)

logger.info('This is not a log message')
