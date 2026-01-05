#!/usr/bin/env python3

import os
import ast
import inspect
import astunparse
import colors

func_def_color      = colors.red
func_name_color     = colors.green
func_arg_color      = colors.blue
func_arg_type_color = colors.yellow

class FunctionFinder(ast.NodeVisitor):

    def __init__(self):
        self.functions = []

    def visit_FunctionDef(self, node):
        self.functions.append({'name': node.name, 'arguments': node.args, 'node': node})
        self.generic_visit(node)

    def report(self):
        for defn in self.functions:
            name = func_name_color(defn['name'])
            args = []
            for arg in defn['arguments'].args:
                argname = arg.arg
                formatted_arg = func_arg_color(argname)
                if arg.annotation:
                    ty = func_arg_type_color(arg.annotation.id)
                    formatted_arg += " of type {}".format(ty)
                args.append(formatted_arg)
            args_list = ', '.join(args)
            DEF = func_def_color('function')
            print(f"{DEF} {name}({args_list})")


source = """
def foo(x):
    return x**2

def pow(base:float, power:float) -> float:
    return base**power
"""

# source = inspect.getsource(os)

tree = ast.parse(source)

function_finder = FunctionFinder()
function_finder.visit(tree)
function_finder.report()

unparsed = astunparse.unparse(tree)

