#!/usr/bin/python3

# Get source code for os
os_module_source_code = __import__("os").__loader__.get_source("os")
# print(os_module_source_code)

def getsource(module, pretty = False):
    src = module.__loader__.get_source(module.__name__)
    if pretty:
        hdr = "Source code for %s" % module.__name__
        hdr = '='*len(hdr) + '\n' + hdr + '\n' + '='*len(hdr) + '\n'
        src = hdr + src
    return src

# We can do it with user-defined modules too.
__import__("sys").path.append('/tmp')
f = open('/tmp/testmodule.py', 'w+')
f.write('def funky(x):\n\tprint("Yo mama weighs %s kee-los" % x)')
f.close()

import testmodule

# Note: The source code is not loaded into ram when we begin, though
# the running python program is. As such, if we place the following line:
# __import__('os').remove('/tmp/testmodule.py')
# at this point in the source code, then in the remainder of the code:
#
# (1) The line testmodule.funky(3) will execute correctly, since the
# bytecode for testmodule.py *is* loaded into memory after the import.
# (2) The line containing getsource(testmodule) raises an ImportError,
# since the raw python source code of testmodule was *not* loaded into
# memory when we imported it. As such, removing the module from disk
# after importing it causes the getsource() call to fail. 
# Note: Of course, the python source for testmodule had to be somewhere
# in memory at *some* point, since the python3 binary had to parse it.
# However, this source code is not in memory in an introspectable way,
# In the sense that we can't access it by calling
# module.__loader__.get_source(module.__name__), and indeed it may not
# be anywhere in memory by the time we get to the getsource() call, 
# since the CPython implementation may have already free()'d and 
# possibly overwritten the memory that (all or part of) the original 
# source was  allocated. Alright, enough of this obsessive typing of 
# obvious shit. Sorry, future self. I'm currently recovering from 
# surgery, and I'm on some pretty heavy narcotic pain meds. ;-P

testmodule.funky(3)
print(getsource(testmodule))
