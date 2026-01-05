#!/usr/bin/env python3

__all__ = [
    'axlines',
]

def axlines():
    import matplotlib.pyplot as plt
    ax = plt.gca()
    ax.axhline(0.0, linestyle='--', color='k', alpha=0.5)
    ax.axvline(0.0, linestyle='--', color='k', alpha=0.5)

