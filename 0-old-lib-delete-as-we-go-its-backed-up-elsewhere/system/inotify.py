#!/usr/bin/env python3

__all__ = [
    'inotify',
]

class inotify:

    EVENTS = [
        'ACCESS',
        'MODIFY',
        'CREATE',
        'OPEN',
        'ATTRIB',
        'DELETE',
        'CLOSE',
        'CLOSE_WRITE',
        'CLOSE_NOWRITE',
        'MOVED_FROM',
        'MOVED_TO',
        'ACCESS',
        'ISDIR',
    ]


    def __new__(
        cls,
        path,
        events=all,
        regex='.*',
        filter=lambda pathname: True,
        max_events=float('inf'),
    ):

        # This class's __new__ is a generator.
        # Deal with it.

        import os
        import re
        import sys
        import shutil
        import subprocess

        if sys.platform != 'linux':
            raise OSError(f"inotify_watch is only supported on linux.")

        if not shutil.which('inotifywait'):
            raise FileNotFoundError(
                f"You don't seem to have the inotifywait binary in your PATH. "
                f"Please install inotify-tools from your package manager or from "
                f"https://github.com/inotify-tools/inotify-tools in order to use "
                f"this package's inotify function."
            )

        EVENTS = inotify.EVENTS

        if events is all:
            events = EVENTS
        else:
            for event in events:
                if event not in EVENTS:
                    events_list = ', '.join(EVENTS)
                    raise ValueError(f"recognized events are: {events_list}")

        events_to_monitor = events

        if os.path.isdir(path):
            command = ('inotifywait', '-qmr', path)
        else:
            command = ('inotifywait', '-qm', path)

        p = subprocess.Popen(
            command,
            stdout = subprocess.PIPE,
            stderr = subprocess.PIPE,
        )

        matches = []

        while True:

            line = p.stdout.readline()

            if line is None:
                print("Stream finished.")
                break

            event_regex = '|'.join(EVENTS)

            line = line.decode().strip()
            match = re.match(f'(.+) ({event_regex}[A-Z_,]+)( .+)?', line)
            try:
                dirname, event_string, basename = match.groups()
                event_types = event_string.split(',')
                if basename is None:
                    pathname = dirname
                    assert os.path.isdir(pathname)
                else:
                    assert basename.startswith(' ')
                    basename = basename[1:]
                    pathname = os.path.join(dirname, basename)
                    assert os.path.exists(pathname)
            except Exception as err:
                print(f"Got line with unexpected structure: '{line}'")
                print(f"Exception was:", err)
                __import__('IPython').embed()
                continue

            # make sure we're only getting events we know about.
            for event_type in event_types:
                if not event_type in EVENTS:
                    raise ValueError(f"Got unknown event type: {event_type} on line {line!r}")

            # make sure we only yield events we're monitoring for.
            if not set(event_types) & set(events_to_monitor):
                continue

            # apply the user's regex
            if not re.search(regex, pathname):
                print(f"pathname failed user regex check: {pathname}")
                continue

            # apply the user's pathname filtering function
            if not filter(pathname):
                print(f"pathname failed user filter check: {pathname}")
                continue

            match = (pathname, event_types)
            message = yield match
            matches.append(match)

            if message is None:
                pass
            elif isinstance(message, str):
                regex = message
            elif callable(message):
                filter = message

            if len(matches) >= max_events:
                break

        return matches

