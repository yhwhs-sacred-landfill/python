#!/usr/bin/python3

import sys
import numpy as np
from PIL import Image

def PIL2array(img):
    return np.array(img.getdata(), np.uint8).reshape(img.size[1], img.size[0], 3)

def array2PIL(arr, size):
    mode = 'RGBA'
    arr = arr.reshape(arr.shape[0]*arr.shape[1], arr.shape[2])
    if len(arr[0]) == 3:
        arr = np.c_[arr, 255*np.ones((len(arr), 1), np.uint8)]
    return Image.frombuffer(mode, size, arr.tostring(), 'raw', mode, 0, 1)

def main():
    img = Image.open('image.jpg')
    # np_frame = np.array(img.getdata())
    arr = PIL2array(img)
    img2 = array2PIL(arr, img.size)
    img2.save('image.png')

if __name__ == '__main__':
    main()

sys.exit(0)

######################

from PIL import Image
import numpy as np
im_frame = Image.open('image.jpg')
np_frame = np.array(im_frame.getdata())

final = Image.fromarray(np_frame, "RGB")
final.save("image.png")

######################

from PIL import Image
import numpy as np

data = np.random.random((100,100))

# Rescale to 0-255 and convert to uint8
rescaled = (255.0 / data.max() * (data - data.min())).astype(np.uint8)

im = Image.fromarray(rescaled, "RGB")
im.save('test.png')

######################
