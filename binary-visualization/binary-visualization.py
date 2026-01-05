#!/usr/bin/env python3

"""
    Visualize binaries without knowing what's in them.

    # To create a raw audio file from an mp3:
    ffmpeg -i audio.mp3 -f s16le -acodec pcm_s16le audio-mp3.raw

    # To create a raw video file from an mp4:
    ffmpeg -i video.mp4 -c:v rawvideo -pix_fmt yuv420p video-mp4.yuv

    # To extract the first part of your hard disk
    sudo dd if=/dev/sda of=dev-sda.bin bs=1M count=32

"""

import os
import sys
import seaborn
import argparse
import numpy as np
import multiprocessing as mp
import matplotlib.pyplot as plt

def get_coordinates(input_path):
    binary = np.fromfile(input_path, dtype=np.uint8)
    coords = np.stack([binary[:-1], binary[+1:]]).T
    return coords

def plot_coordinates(input_path, max_bytes=None, output_path=None):
    coords = get_coordinates(input_path)
    if max_bytes is not None:
        coords = coords[:max_bytes]
    x = coords[:, 0]
    y = coords[:, 1]
    fig, ax = plt.subplots(figsize=(12, 10))
    ax.scatter(x, y, s=2, alpha=0.1)
    ax.set_xlim(0, 255)
    ax.set_ylim(0, 255)
    ax.set_title(input_path)
    ax.grid(False)
    if output_path is None:
        output_path = build_output_path(input_path, DEFAULT_OUTPUT_DIR)
    plt.savefig(output_path)
    print(f"Generated {output_path}")
    plt.close('all')

def build_output_path(input_path, output_dir):
    basename = os.path.basename(input_path)
    stem = basename.replace('.', '-')
    output_path = os.path.join(output_dir, f"{stem}.png")
    return output_path


if __name__ == '__main__':

    seaborn.set()

    input_paths = [
        'ascii.txt',
        'binary.elf',
        'dev-sda.bin',
        'kernel.elf',
        'chinese.txt',
        'image.jpg',
        'image.png',
        'video.mp4',
        'video.webm',
        'audio.mp3',
        'audio-mp3.raw',
        'video-mp4.yuv',
        'video-webm.yuv',
        'image-jpg.bmp',
        'image-png.bmp',
    ]
    input_paths = [f'binaries/{p}' for p in input_paths]

    DEFAULT_OUTPUT_DIR = 'plots-binary-visualization'

    # argparse arguments
    output_dir = DEFAULT_OUTPUT_DIR
    max_bytes = 1_000_000

    os.makedirs(output_dir, exist_ok=True)

    jobs = [(input_path, max_bytes) for input_path in input_paths]

    with mp.Pool(mp.cpu_count()) as pool:
        pool.starmap(plot_coordinates, jobs)

