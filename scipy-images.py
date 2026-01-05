#!/usr/bin/python3

import numpy as np
import scipy.misc
from PIL import Image

img = Image.open('test.png')
img.load()
old_data = np.asarray(img, dtype = "int32")
new_data = 255 - old_data
scipy.misc.toimage(new_data).save('iem.png')
