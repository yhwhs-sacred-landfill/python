#!/usr/bin/env python

import os
import tomllib
import textwrap

files = os.popen(f'find . -type f -name "*.md"').read().splitlines()
files = [f for f in files if not os.path.basename(f).startswith('_') and 'Makefile' not in f]
for file in files:
    print('='*len(file))
    print(file)
    print('='*len(file))
    d = tomllib.load(open(file, 'rb'))
    clips = []
    for k, v in d['o'].items():
        clip_title = k.replace('-', ' ').capitalize()
        clip = textwrap.dedent(f"""
            ### {clip_title}
            start = {v['start']}
            end = {v['end']}
            """
        )
    clips.append(clip)
    clips = [textwrap.indent(c, ' '*8) for c in clips]
    clips = '\n\n'.join(clips)
    content = textwrap.dedent(f"""\
        ## Link
        {d['i']['url']}

        ## Clips
        {clips}
        """
    )
    dn, bn = os.path.split(file)
    pn = f"{dn}/_{bn}"
    with open(pn, 'w') as fp:
        fp.write(content)
