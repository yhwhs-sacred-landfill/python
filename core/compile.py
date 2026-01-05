#!/usr/bin/python3

# Compile will turn string object into python code objects 
# that can be executed using eval() or exec()

# From help(compile)
# "The mode must be 'exec' to compile a module, 'single' to compile a
#  single (interactive) statement, or 'eval' to compile an expression."

# Note: it is just a convention to use "<string>" for the second argument
# (the "filename" argument) if the code was not read from a file.

# Preliminary note: exec and eval can take arguments specifying
# a dict of globals and/or locals
eval("print(x if glob else 'Meh')", {'glob':True},  {'x':666})
eval("print(x if glob else 'Meh')", {'glob':False}, {'x':666})
exec("print(x if glob else 'Meh')", {'glob':True},  {'x':666})
exec("print(x if glob else 'Meh')", {'glob':False}, {'x':666})


# We can compile a single statement
code = compile("print('Yo mama fat!')", "yomamafat", "eval")
exec(code)
eval(code)

# These all work
exec(compile('print("Yo mama so fat")', "<string>", "exec"))
exec(compile('print("Yo mama so fat")', "<string>", "eval"))
exec(compile('print("Yo mama so fat")', "<string>", "single"))
eval(compile('print("Yo mama so fat")', "<string>", "exec"))
eval(compile('print("Yo mama so fat")', "<string>", "eval"))
eval(compile('print("Yo mama so fat")', "<string>", "single"))


fp = open("/tmp/yomama.py", "w+")
fp.write("""
print("Executing module yomama.py")
def boop(): 
    print("Yo mama so fat, I mean she be fat as fuck!")
def beep(): 
    print("Calling yo mama fat...")
    boop()
""")
fp.close()

# We can compile a file, if we open it and read it out as a string
code = open("/tmp/yomama.py", "r").read()

mod = compile(code, "/tmp/yomama.py", "exec")
exec(mod)
beep()
del mod, beep, boop

mod = compile(code, "/tmp/yomama.py", "exec")
eval(mod)
beep()
del mod, beep, boop




