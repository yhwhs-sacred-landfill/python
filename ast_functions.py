#!/usr/bin/env python3

import os
import ast
import inspect
import astunparse
import pprint

from collections import defaultdict

class function:
    def __init__(self, node):
        self.name = node.name
        self.args = node.args
        self.body = [stmt for stmt in node.body]
        self.returns = node.returns

    def __len__(self):
        first = self.body[0]
        last = self.body[-1]
        return 2 + (last.lineno - first.lineno)

    def _format_args(self):
        args = []
        for arg in self.args.args:
            args.append(arg.arg)
        return ', '.join(args)

    def __repr__(self):
        fmt_args = self._format_args()
        return f"def {self.name}({fmt_args}):"

class FunctionFinder(ast.NodeVisitor):

    def __init__(self):
        self.funcs = []

    def visit_FunctionDef(self, node):
        func = function(node)
        self.funcs.append(func)
        self.generic_visit(node)

    def print(self):
        """ rewrite all imports in a file,
            1. imports first
            2. then from_imports
            3. and sort each of the above by length
        """
        for func in sorted(self.funcs, key=len):
            length = len(func)
            print(f"{length:03d}: {func}")


import os

module = os
source = inspect.getsource(module)
tree = ast.parse(source)
finder = FunctionFinder()
finder.visit(tree)
finder.print()

#unparsed = astunparse.unparse(tree)

