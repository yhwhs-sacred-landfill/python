#!/usr/bin/env python3

__all__ = [
    'read_image',
    'write_image',
    'resize_image',
    'rgbgr',
]

def read_image(path):
    import cv2
    img = cv2.imread(path)
    return img


def write_image(img, path):
    import cv2
    ret = cv2.imwrite(path, img)
    return ret


def resize_image(img, scale):
    import cv2
    if isinstance(scale, (int, float)):
        resized_img = cv2.resize(img, (0, 0), fx=scale, fy=scale)
    elif isinstance(scale, (tuple, list)) and len(scale) == 2:
        x_scale, y_scale = scale
        resized_img = cv2.resize(img, (x_scale, y_scale))
    else:
        raise TypeError(f"Got bad type for scale: {type(scale).__name__}")
    return resized_img


def rgbgr(img):
    """ Turns BGR (opencv) to RGB (everything else) and vice versa. """
    img2 = img.copy()
    img2[:, :, 0] = img[:, :, 2]
    img2[:, :, 2] = img[:, :, 0]
    return img2

