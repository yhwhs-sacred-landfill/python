#!/usr/bin/env python3

# this is in mainline git python in Lib/graphlib.
t=TopologicalSorter()
t.add('jason', 'susie', 'scott')
t.add('mei', 'meimom', 'meidad')
t.add('meimom', 'china')
t.add('meidad', 'china')
t.add('susie', 'popso')
t.add('scott', 'jim wilkes')
print([*t.static_order()])
