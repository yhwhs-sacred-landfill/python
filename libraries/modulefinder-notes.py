#!/usr/bin/python3

# modulefinder
import modulefinder, sys
m = modulefinder.ModuleFinder()
m.find_module('os',    sys.path)
m.find_module('bs4',   sys.path)
m.find_module('array', sys.path)    # Apparently a .so file!
m.find_module(sys,     sys.path)    # ImportError: No module named 'sys'

