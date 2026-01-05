import os
import shutil
import textwrap

from behave import *

@given('we have cowsay installed')
def step_impl(context):
    context.cowsay = shutil.which('cowsay')
    assert context.cowsay

@when('we call cowsay')
def step_impl(context):
    context.result = os.popen(f"{context.cowsay} testing").read()

@then('it should display an ascii cow')
def step_impl(context):
    context.desired = textwrap.dedent("""\
     _________ 
    < testing >
     --------- 
            \   ^__^
             \  (oo)\_______
                (__)\       )\/\\
                    ||----w |
                    ||     ||
    """)
    assert context.desired.strip() == context.result.strip()
