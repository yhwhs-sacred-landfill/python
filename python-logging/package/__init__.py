print('Entering __init__')

def f0():
    print(f"In f0")

from .one import *
from .two import *

print('Exiting __init__')
