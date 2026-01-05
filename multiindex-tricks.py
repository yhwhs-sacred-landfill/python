#!/usr/bin/env python3

import os
import sys
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

df = pd.DataFrame(
    [
        list('abcd'),
        list('efgh'),
        list('ijkl'),
        list('mnop'),
    ],
    columns = pd.MultiIndex.from_product(
        [['one', 'two'], ['first', 'second']]
    ),
    index = pd.MultiIndex.from_product(
        [['best', 'worst'], ['top', 'bottom']]
    ),
)

df.xs('best',  level=0, axis=0)
df.xs('worst', level=0, axis=0)
df.xs('top',   level=1, axis=0)
df.xs('bottom',level=1, axis=0)

df.xs('one',   level=0, axis=1)
df.xs('two',   level=0, axis=1)
df.xs('first', level=1, axis=1)
df.xs('second',level=1, axis=1)

