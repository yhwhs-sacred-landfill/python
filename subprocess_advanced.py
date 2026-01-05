#!/usr/bin/env python3

subprocess.run('cowsay', shell=True, input=b'hello')
subprocess.run('cowsay', shell=True, input=b'hello', capture_output=True).stdout.decode()

subprocess.getoutput('cowsay', shell=True, input=b'hello')
