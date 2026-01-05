import platform
from IPython import get_ipython # necessary!
from IPython.core.magic import register_line_cell_magic

@register_line_cell_magic
def xc(line, cell=None):
    import subprocess
    if cell is None:
        # called as %xc (line magic)
        data = line
    else:
        # called as %%xc (cell magic)
        data = re.sub('\n+$', '\n', cell)

    s = data.encode()

    if platform.system() == 'Linux':
        p = subprocess.Popen(
            ['xclip', '-selection', 'p'],
            stdin = subprocess.PIPE,
        )
        p.communicate(s)

        p = subprocess.Popen(
            ['xclip', '-selection', 'c'],
            stdin = subprocess.PIPE,
        )
        p.communicate(s)

    elif platform.system() == 'Darwin':

        p = subprocess.Popen(
            ['pbcopy'],
            stdin = subprocess.PIPE,
        )
        p.communicate(s)

@register_line_cell_magic
def ipython_profile_create():
    """
    The real config that I spent so long looking for is in:
    ~/.ipython/profile_default/ipython_config.py

    The reason I didn't find it for so long is that it didn't exist, lol.

    Had to run some dumb "generate my a config" type of command
    (`ipython profile create`) in order to generate a config file,
    which is now much easier to use than the previous method
    of fucking around with traitlets until I got sad.

    Woo!
    """

    if not os.path.exists(os.path.expanduser(
        "~/.ipython/profile_default/ipython_config.py")):
        os.system("ipython profile create")

