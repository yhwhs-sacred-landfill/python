#!/usr/bin/env python3

"""
    Distro Linux
    ============

    A Distributed Distribution.
"""

import os
import re
import sys
import requests
import subprocess

GNU         = lambda s: f'https://git.savannah.gnu.org/git/{s}'
NONGNU      = lambda s: f'https://git.savannah.nongnu.org/git/{s}'
KERNEL      = lambda s: f'https://git.kernel.org/pub/scm/{s}'
GITHUB      = lambda s: f'https://github.com/{s}'
GITLAB      = lambda s: f'https://gitlab.com/{s}'
FREEDESKTOP = lambda s: f'https://gitlab.freedesktop.org/{s}'
SOURCEWARE  = lambda s: f'git://sourceware.org/git/{s}'
NEEDSFORK   = lambda s: f'fork::{s}'

# begin from:
# http://www.linuxfromscratch.org/lfs/view/systemd/
#
# if value is a string, we're done.
# if value is callable, we'll call it with the key.
core = dict(
    acl = NONGNU,
    attr = NONGNU,
    autoconf = GNU,
    automake = GNU,
    bash = GNU,
    bc = GITHUB('gavinhoward/bc'),
    binutils = SOURCEWARE('binutils-gdb'),
    bison = GNU,
    bzip2 = SOURCEWARE,
    check = GITHUB('libcheck/check'),
    coreutils = GNU,
    dejagnu = GNU,
    diffutils = GNU,
    e2fsprogs = KERNEL('fs/ext2/e2fsprogs'),
    elfutils = SOURCEWARE,
    expat = GITHUB('libexpat/libexpat'),
    expect = GITHUB('aeruder/expect'),
    file = GITHUB('file/file'),
    findutils = GNU,
    flex = GITHUB('westes/flex'),
    gawk = GNU,
    gcc = SOURCEWARE, # or 'git://gcc.gnu.org/git/gcc.git'
    gdbm = GNU,
    gettext = GNU,
    glibc = SOURCEWARE,
    gmp = NEEDSFORK('https://gmplib.org/download/gmp/gmp-6.2.0.tar.lz'), # or GITHUB('alisw/GMP')
    gperf = GNU,
    grep = GNU,
    groff = GNU,
    grub = GNU,
    gzip = GNU,
    iana_etc = GITHUB('sethwklein/iana-etc'), # or GITHUB('Mic92/iana-etc')
    inetutils = GNU,
    intltool = GITHUB('cgwalters/intltool-git-mirror'),
    iproute2 = KERNEL('network/iproute2/iproute2'),
    kbd = KERNEL('linux/kernel/git/legion/kbd'),
    kmod = KERNEL('utils/kernel/kmod/kmod'),
    less = NEEDSFORK('http://greenwoodsoftware.com/less/less-562.tar.gz'),
    libcap = KERNEL('libs/libcap/libcap'),
    libffi = GITHUB('libffi/libffi'),
    libpipeline = NONGNU,
    libtool = GNU,
    linux = KERNEL('linux/kernel/git/torvalds/linux'),
    m4 = GNU,
    make = GNU,
    man_db = NONGNU,
    man_pages = KERNEL('docs/man-pages/man-pages'),
    meson = GITHUB('mesonbuild/meson'),
    minix = f'https://github.com/Stichting-MINIX-Research-Foundation/minix',
    mpc = f'https://scm.gforge.inria.fr/anonscm/git/mpc/mpc.git',
    mpfr = NEEDSFORK('https://ftp.gnu.org/gnu/mpfr/mpfr-4.1.0.tar.gz'),
    ncurses = GITHUB('mirror/ncurses'),
    ninja = GITHUB('ninja-build/ninja'),
    openssl = GITHUB('openssl/openssl'),
    patch = GNU,
    perl5 = GITHUB('Perl/perl5'),
    pkg_config = FREEDESKTOP('pkg-config/pkg-config'),
    procps = GITLAB('procps-ng/procps'),
    psmisc = GITLAB('psmisc/psmisc'),
    python = GITHUB('python/cpython'),
    readline = GNU,
    sed = GNU,
    shadow = GITHUB('shadow-maint/shadow'),
    systemd = GITHUB('systemd/systemd'),
    tar = GNU,
    tcl = GITHUB('tcltk/tcl'),
    texinfo = GNU,
    time_zone_data = GITHUB('eggert/tz'), # https://www.iana.org/time-zones
    util_linux = KERNEL('utils/util-linux/util-linux'),
    vim = GITHUB('vim/vim'),
    xml_parser = GITHUB('chorny/XML-Parser'),
    xz_utils = 'https://git.tukaani.org/xz.git',
    zlib = GITHUB('madler/zlib'),
    zstd = GITHUB('facebook/zstd'),
)

extra = dict(
    ltrace = GITLAB('cespedes/ltrace'),
    python_unix = GITHUB('notarealdeveloper/unix'),
    simple_key_logger = GITHUB('gsingh93/simple-key-logger'),
    strace = GITHUB('strace/strace'),
    tmux = GITHUB('tmux/tmux'),
    tmux_conf = GITHUB('notarealdeveloper/tmux.conf'),
)

repos = {**core, **extra}

repos = {key.replace('_', '-') : value for key, value in repos.items()}

for key, value in repos.items():
    if callable(value):
        repos[key] = value(key)
    elif isinstance(value, str):
        pass
    else:
        raise TypeError(f"Impossible situation reached.")

import pprint
pprint.pprint(repos)

def format_output(process):
    outputs = [process.stdout.decode(), process.stderr.decode()]
    return '\n'.join(outputs)

def run_command(command, name):
    try:
        process = subprocess.run(
            command,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
        )
        if process.returncode != 0:
            raise Exception(format_output(process))
    except Exception as exc:
        return exc
    else:
        return format_output(process)

def try_get(name, url, root_dir):

    saved_dir = os.getcwd()
    os.makedirs(root_dir, exist_ok=True)
    os.chdir(root_dir)

    if url.startswith('fork::'):
        _, url = url.split('fork::')
        output_path = os.path.basename(url)
        command = ['wget', '-O', output_path, url]
    else:
        output_path = name
        command = ['git', 'clone', url, output_path]

    if os.path.exists(output_path):
        return "File exists: {output_path}"

    ret = run_command(command, name)
    if isinstance(ret, (BaseException, Exception)):
        print(f"{name}: failure. {ret}")
    else:
        print(f"{name}: success.")

    os.chdir(saved_dir)
    return ret

DISTRO_DIR = 'distro'

jobs = [(name, url, DISTRO_DIR) for name, url in repos.items()]

#debug = ('gmp', 'glibc', 'gcc', 'libffi', 'ncurses', 'man-pages', 'xz')
#ins = lambda url: [x in url for x in debug]
#jobs = [j for j in jobs if any(ins(j[1]))]

with mp.Pool(mp.cpu_count()) as pool:
    results = pool.starmap(try_get, jobs)



