#!/usr/bin/python3

import os

# The entire family is described by the regex
# os.exec[lv]p?e?

# os.execl("/usr/bin/cowsay", "cowsay", "holy fuck syscalls")
# os.execv("/usr/bin/cowsay", ["cowsay", "holy fuck syscalls"])

# Variants with a "p" use the PATH variable, so we can just do this.
# os.execlp("cowsay", "cowsay", "holy fuck syscalls")
os.execvp("cowsay", ["cowsay", "holy fuck syscalls"]) # My favorite

# These variants let us specify the new proc's environment variables
# os.execlpe("cowsay", "cowsay", "holy fuck syscalls", {})
# os.execvpe("cowsay", ["cowsay", "holy fuck syscalls"], {})

