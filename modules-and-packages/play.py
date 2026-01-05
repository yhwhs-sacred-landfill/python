#!/usr/bin/python3

from module import library
library.funky(0)

import module
module.library.funky(1)

__import__("module").library.funky(2)

import module.library as ml
ml.funky(3)

# This appears to be a minor bug in the __import__ syntax...
__import__("module.library").library.funky(4)
