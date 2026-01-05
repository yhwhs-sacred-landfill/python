#!/usr/bin/python3

__all__ = [
    'iter_video',
    'detect_background',
]

import os
import cv2
import numpy as np

def iter_video(video_path):

    import cv2

    capture = cv2.VideoCapture(video_path)

    while True:

        have_more, frame = capture.read()

        if not have_more:
            break

        yield frame

    capture.release()


def detect_background(video_path):

    cap = cv2.VideoCapture(video_path)

    fgbg = cv2.createBackgroundSubtractorKNN()

    done = False

    while not done:

        ret, frame = cap.read()

        fgmask = fgbg.apply(frame)

        try:
            cv2.imshow('frame', fgmask)
        except:
            done = True

        # detect if the user pressed the 'escape' key
        k = cv2.waitKey(30) & 0xff
        if k == 27:
            done = True

    cap.release()
    cv2.destroyAllWindows()


def _example():

    video_path = 'video.mp4'

    os.makedirs('video', exist_ok = True)

    for n, img in enumerate(iter_video(video_path)):

        #size = (960, 540)
        #img = cv2.resize(img, size)
        #img = np.mean(img, axis=2, keepdims = True)
        img = 2*img
        img = np.clip(img, 0, 255)
        img = cv2.Canny(img, 0, 255)
        cv2.imwrite(f'video/{n:05d}.jpg', np.transpose(img, (1,0)))
        print(f"Finished frame {n:05d}")

