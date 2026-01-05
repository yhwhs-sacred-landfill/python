import os
import time
import shutil
import tempfile
import textwrap
import subprocess
import numpy as np

from behave import *

def read_image(path):
    import cv2
    img = cv2.imread(path)
    return img

def rgbgr(img):
    """ Turns BGR (opencv) to RGB (everything else) and vice versa. """
    img2 = img.copy()
    img2[:, :, 0] = img[:, :, 2]
    img2[:, :, 2] = img[:, :, 0]
    return img2

@given('we have xcowsay installed')
def step_impl(context):
    context.xcowsay = shutil.which('xcowsay')
    assert context.xcowsay

@when('we call xcowsay')
def step_impl(context):
    proc_xcowsay = subprocess.Popen([context.xcowsay, '--at', '0,0', 'testing'])
    context.dirname = dirname = tempfile.mkdtemp()
    image_path = f"{dirname}/xcow.png"
    time.sleep(0.5)
    proc_scrnshot= subprocess.run(['scrot', '-a', '0,0,500,300', image_path])
    while not os.path.exists(image_path):
        time.sleep(0.1)
    context.image_path = image_path

@then('it should display a graphical cow')
def step_impl(context):
    image_path = context.image_path
    img = rgbgr(read_image(image_path))
    left_eye_idx = (84, 258)
    desired_left_eye_color = (0x00, 0x00, 0x80)
    observed_left_eye_color = tuple(img[left_eye_idx])
    assert desired_left_eye_color == observed_left_eye_color

    nose_idx = (105, 284)
    observed_nose_color = tuple(img[nose_idx])
    desired_nose_color = (0xff, 0xff, 0xff)
    assert desired_nose_color == observed_nose_color
    assert context.dirname.startswith('/tmp/')
    shutil.rmtree(context.dirname)
