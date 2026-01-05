#!/usr/bin/env python3

# what i wish logging were like

import panopticon
panopticon.log_lines_matching(alpha, regex='.*=.*')
panopticon.sed_lines_matching(alpha, '(.*) (print[(])(.*)', '\1 logging.debug(\2')
panopticon.set_breakpoints(alpha, regex='.*=.*')
panopticon.skip_lines_matching(alpha, regex='.*del .*')
panopticon.stfu(alpha) # alpha will never print anything
panopticon.log_function_entry_and_exit(alpha.submodule)
