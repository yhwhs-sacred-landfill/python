#!/usr/bin/env python3

import struct
struct.pack("!BBHH4s", 0x42, 0x43, 0x69, 0x70, b"ABC").hex()
