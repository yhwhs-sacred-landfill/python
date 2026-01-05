#!/usr/bin/env python3

import gnupg
gpg = gnupg.GPG()

#gki = gpg.gen_key_input()
gki = gpg.gen_key_input(key_length=4096)

gk = gpg.gen_key(gki)

assert gk.gpg == gpg

# this default seems wrong.
# gpg --list-keys shows keys I generated this way.
assert gpg.gnupghome is None

