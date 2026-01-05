#!/usr/bin/env python3

# import OpenSSL  # also worth exploring

# pacman -S python-gpgme
import gpg

ctx = gpg.core.Context(armor=True)
key = ctx.get_key('BCD0ED53839425D4C431A2277B98ED98E713A24D')
# ^ got this key fingerprint from gpg --list-keys

keys = list(ctx.keylist(pattern='jason@', secret=False))

text = "Beep beep boop this is a secret".encode()

ciphertext, result, sign_result = ctx.encrypt(
    text,
    recipients=keys,
    always_trust=True,
    add_encrypt_to=True,
)

