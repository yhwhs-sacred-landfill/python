#!/usr/bin/env python3

__all__ = [
    'take_screenshot',
    'get_screen_resolution',
]

def take_screenshot():
    import os
    import cv2
    import tempfile
    fd, path = tempfile.mkstemp(suffix=".png")
    subprocess.run(["import", "-window", "root", path])
    screenshot = cv2.imread(path)
    try:
        os.remove(path)
    except:
        pass
    return screenshot

def get_screen_resolution():
    from tkinter import Tk
    root = Tk()
    height = root.winfo_screenheight()
    width = root.winfo_screenwidth()
    result = (width, height)
    root.withdraw()
    return result
