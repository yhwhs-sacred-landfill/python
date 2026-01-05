#!/usr/bin/env python3

import os
import ast
import inspect
import astunparse
import pprint

from collections import defaultdict

class ImportFinder(ast.NodeVisitor):

    """
    Import(alias* names)
    ImportFrom(identifier? module, alias* names, int? level)
    alias = (identifier name, identifier? asname)

    source: https://docs.python.org/3/library/ast.html
    """

    def __init__(self):
        self.imports = defaultdict(list)

    def visit_Import(self, node):
        for alias in node.names:
            source = f"import {alias.name}"
            if alias.asname:
                source += f" as {alias.asname}"
            self.imports["import"].append(source)
        self.generic_visit(node)

    def visit_ImportFrom(self, node):
        identifier = node.module
        for alias in node.names:
            source = f"from {identifier} import {alias.name}"
            if alias.asname:
                source += f" as {alias.asname}"
            self.imports["import_from"].append(source)
        self.generic_visit(node)

    def print(self):
        """ rewrite all imports in a file,
            1. imports first
            2. then from_imports
            3. and sort each of the above by length
        """
        for line in sorted(self.imports['import'], key=len):
            print(line)
        for line in sorted(self.imports['import_from'], key=len):
            print(line)

source = """
import abc
from asyncio import *
import os, sys
from os import system, path
import os as this, sys as that
from os import getenv, environ as environment
import collections.abc as collections_abc
from sys import modules as sys_modules
"""

source = inspect.getsource(os)

tree = ast.parse(source)

import_finder = ImportFinder()
import_finder.visit(tree)
import_finder.print()

unparsed = astunparse.unparse(tree)

