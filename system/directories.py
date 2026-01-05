#!/usr/bin/env python3

__all__ = [
    'is_git_repo',
]

def is_git_repo(path=None):
    path = path or os.getcwd()
    return os.path.exists(f"{path}/.git/objects")

