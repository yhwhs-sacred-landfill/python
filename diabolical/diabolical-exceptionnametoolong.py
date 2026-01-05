#!/usr/bin/env python3

import re, sys
ExceptionNameTooLongException = type(re.sub('[][)(}{><.!?@#$%^&*:",\'=+ \-_\n/|\\\\]', '', open(sys.argv[0]).read())+'Exception', (Exception,), {})
raise ExceptionNameTooLongException("Exception name too long")
