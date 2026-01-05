#!/usr/bin/python3

import os
import sys
import glob
import textwrap
import subprocess

import gkeepapi
# git repo: 'https://github.com/kiwiz/gkeepapi'

keep = gkeepapi.Keep()
success = keep.login(
    'letshaveanadventure@gmail.com',
    'Youalwaysgoass2mouth@gma',
)
assert success == True

dump = keep.dump()
assert type(dump) == dict
assert list(dump.keys()) == ['keep_version', 'labels', 'nodes']
assert type(dump['labels']) == list # These are the categories you've made.
assert type(dump['nodes']) == list  # These are the notes you've written.

nodes = dump['nodes'] # this is just the metadata


num_shells = 0
long_notes = 0
weird_notes = 0
for node in nodes:


    # get the note object
    node_id = node['id']
    note = keep.get(node_id)

    if note is None:
        continue

    # get the relevant attributes
    created_dt = note.timestamps.created
    edited_dt = note.timestamps.edited
    created_date = created_dt.date().strftime('%Y%m%d')
    edited_date  = edited_dt.date().strftime('%Y%m%d')
    text = note.text.strip()
    title = note.title.strip()
    pinned = note.pinned

    # set title to note.title || first nonempty line
    if title == '':
        nonempty_lines = [line for line in text.splitlines() if line]
        if len(nonempty_lines) == 0:
            continue
        else:
            title = nonempty_lines[0]

    # run 'fixnames' on title
    title = title.lower()
    title = re.sub("""[ :.'"]""", '-', title)
    title = re.sub('-$', '', title)
    title = re.sub('-+', '-', title)

    if len(title) > 200:
        title = f'LONG-NOTE-NEEDS-A-NAME-{long_notes:03d}'
        long_notes += 1
    if any(x in title for x in ('[', ']', '/')):
        title = f'WEIRD-NOTE-NEEDS-A-NAME-{weird_notes:03d}'
        weird_notes += 1

    # determine pathname for saved result
    if pinned:
        OUTPUT_DIR = 'keep-notes/pinned'
    else:
        OUTPUT_DIR = 'keep-notes/unpinned'

    os.makedirs(OUTPUT_DIR, exist_ok = True)
    basename = f"{created_date}-edited-{edited_date}-{title}"
    pathname = os.path.join(OUTPUT_DIR, basename)

    with open(pathname, 'w') as fp:
        fp.write(text)

    print(f"Wrote file: {pathname}")


