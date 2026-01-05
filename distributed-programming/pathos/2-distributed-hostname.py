#!/usr/bin/env python3

from pathos.secure import Pipe

# test command and remote host
command1 = 'echo "hello from..."'
command2 = 'hostname'
rhost = 'jaynes'

launcher = Pipe('LauncherSSH')
launcher(command=command1, host=rhost, background=False)
launcher.launch()
print(launcher.response())

launcher(command=command2, host=rhost, background=False)
launcher.launch()
print(launcher.response())

