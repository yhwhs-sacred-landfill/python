#!/usr/bin/env python3

# import OpenSSL  # also worth exploring

# The 'cryptography' library.
# Divided into fernet and hazmat (hazardous materials).

import cryptography
import cryptography.x509
import cryptography.utils
import cryptography.fernet

from cryptography.fernet import Fernet
key = Fernet.generate_key()
cipher_suite = Fernet(key)
cipher_text = cipher_suite.encrypt(b"A really secret message.")
plain_text = cipher_suite.decrypt(cipher_text)

# The low level primitives in "hazardous materials"
import cryptography.hazmat
from cryptography.hazmat.primitives.asymmetric import rsa
from cryptography.hazmat.primitives.asymmetric import ec
from cryptography.hazmat.primitives.ciphers.algorithms import AES
from cryptography.hazmat.primitives.ciphers.algorithms import Blowfish

rsa.generate_private_key(2, 2048)
# prints:
# ValueError: public_exponent must be either 3 (for legacy compatibility) or 65537. Almost everyone should choose 65537 here!

pk = rsa.generate_private_key(65537, 2048)

