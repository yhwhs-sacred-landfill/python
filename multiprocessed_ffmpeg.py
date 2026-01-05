#!/usr/bin/env python3

import os
import re
import sys
import glob
import multiprocessing as mp
from operator import add
from functools import reduce

movies = reduce(add, [glob.glob(pattern) for pattern in ("*.rmvb", "*.mkv")])

def reformat(movie):
    a, b = os.path.splitext(movie)
    newpath = f"{a}.mp4"
    #print(f"ffmpeg -i {movie} -c:a aac {newpath}")
    os.system(f"ffmpeg -i {movie} -c:a aac {newpath}")

with mp.Pool(mp.cpu_count()) as pool:
    pool.map(reformat, movies)
