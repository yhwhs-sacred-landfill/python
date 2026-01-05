#!/usr/bin/env python3

import os
import sys
import subprocess
import numpy as np
import pandas as pd
import tensorflow as tf

import soundfile as sf

def mp3towav(filename):
    if not filename.endswith('.mp3'):
        raise ValueError(f"Expected mp3 file")
    old_filename = filename
    new_filename = filename.replace('.mp3', '.wav')
    subprocess.run(['ffmpeg', '-i', old_filename, new_filename])
    return new_filename

mp3_filename = 'audio.mp3'
wav_filename = mp3towav(mp3_filename)

data, samplerate = sf.read(wav_filename)

print(data)
print(data.shape)

# sf.write('new_file.ogg', data, samplerate)
