#!/usr/bin/env python3

import IPython
from IPython.terminal.embed import InteractiveShellEmbed

shell = InteractiveShellEmbed(
    colors='Linux',
    display_banner=False,
    prompts_class=IPython.terminal.prompts.ClassicPrompts,
    highlight_matching_brackets=False,
    separate_in='',
    separate_out='',
    separate_out2='',
)

shell.mainloop()
