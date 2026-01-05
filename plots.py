#!/usr/bin/env python3

import random
import matplotlib as mpl
import matplotlib.pyplot as plt

### styles
get_random_style = lambda: random.choice(mpl.style.available)
set_random_style = lambda: mpl.style.use(get_random_style())
get_styles       = lambda: mpl.style.available
set_style        = lambda style: mpl.style.use(style)


### cmaps
def get_cmap_names():
    return [attr for attr in dir(plt.cm) if 'Colormap' in type(getattr(plt.cm, attr)).__name__]

def get_cmap(num_colors, name = 'hsv'):
    """ Returns a function that maps each index in 0, 1, ..., n-1
    to a distinct RGB color. The keyword argument name must be
    a standard matplotlib colormap name."""
    return plt.cm.get_cmap(name, num_colors)

def get_random_cmap_name():
    return random.choice(get_cmap_names())

def get_random_cmap(num_colors = 10):
    name = get_random_cmap_name()
    return plt.cm.get_cmap(name, num_colors)



