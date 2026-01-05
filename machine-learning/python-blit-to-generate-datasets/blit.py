#!/usr/bin/env python3

import os
import glob
import random
import itertools
import numpy as np
import matplotlib.colors as colors

import PIL
from PIL import Image
from PIL import ImageDraw
from PIL import ImageFont

background = Image.open("background.jpg")
#foreground = Image.open("foreground-button.png")
#foreground = Image.open("foreground-cat.png").convert('RGBA')

#img = scipy.misc.imread(filename, mode='RGBA')
#img = Image.fromarray(img)

def get_foreground():
    paths = sorted(glob.glob(f"foreground-cat*.png"))
    foregrounds = [Image.open(fn).convert('RGBA') for fn in paths]
    yield from itertools.cycle(foregrounds)

#background = background.resize((2560, 1440), Image.ANTIALIAS)
background = background.resize((2*x for x in background.size), Image.ANTIALIAS)

#draw = ImageDraw.Draw(background)
draw = ImageDraw.Draw(background, mode = 'RGBA')

# resample can be: PIL.Image.NEAREST, PIL.Image.BILINEAR, PIL.Image.BICUBIC

angle = 0

for n, foreground in enumerate(get_foreground()):

    #x_wiggle = (0.10*background.width)*np.sin(2*np.pi*fraction)
    #y_wiggle = (0.10*background.height)*np.cos(2*np.pi*fraction)
    #x = int(fraction * background.width - x_wiggle)
    #y = int(fraction * background.height - y_wiggle)
    x = np.random.randint(0.10*background.width, 0.90*background.width)
    y = np.random.randint(0.10*background.height, 0.90*background.height)

    x -= int(foreground.width  / 2)
    y -= int(foreground.height / 2)
    #x = max(x, 0)
    #y = max(y, 0)

    angle = np.random.randint(-60, 60)
    obj = foreground.rotate(angle, resample = PIL.Image.BICUBIC)

    # from PIL image to numpy array and back again
    ALPHA = False
    if ALPHA:
        array = np.array(obj)
        alpha_mask = 0.65 * array[:,:,3]
        array[:,:,3] = alpha_mask
        mask = Image.fromarray(array, mode = 'RGBA')
    else:
        mask = obj

    background.paste(obj, box = (x, y), mask = mask)
    #angle -= 20
    if n >= 5: break

# see colors.cnames for a list of usable colors
color_name = 'indianred'
color_tuple = colors.to_rgba(color_name)
rgba_color = tuple(int(255*x) for x in color_tuple)

#font_path = '/usr/share/fonts/TTF/DejaVuSans.ttf'
font_path = '/usr/share/fonts/cantarell/Cantarell-Regular.otf'

draw.text(
    (50, 50),
    "Sup bitches?",
    font = ImageFont.truetype(font_path, 64),
    fill = rgba_color,
)

output_path = 'output.png'
background.save(output_path)
os.system(f"xdg-open '{output_path}'")
