#!/usr/bin/env -S python3 -m pdb

# inside pdb
# break filename:linenumber

# for example:
# break /usr/lib/python3.9/site-packages/pandas/core/internals/managers.py:132

import pandas as pd
df = pd.DataFrame(['a','b'], index=[4,5])
