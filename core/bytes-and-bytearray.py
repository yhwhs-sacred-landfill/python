#!/usr/bin/python3

# The ascii() builtin behaves intelligently on the ascii subset of utf-8
print(ascii(8) == '8' == b'\x38'.decode('utf'))
# Usually like str or repr, but not on non-ascii
print("str('蝥')   == %s" % str('蝥'))
print("repr('蝥')  == %s" % repr('蝥'))
print("ascii('蝥') == %s" % ascii('蝥'))

# These are reminiscent of the two inverse functions chr and ord
print("ord('▲') == 9650 gives: %s" % (ord('▲') == 9650))
print("chr(9650) == '▲' gives: %s" % (chr(9650) == '▲'))

# The bytes() builtin is long-hand for b"stuff"
print(b'cake'== bytes('cake', 'utf'))

# Characters are an abstraction. Bytes are specific.
# We *encode* characters -> bytes (utf-8 is the default)
print("'▲'.encode('utf') == %s" % '▲'.encode('utf'))
print("'▲'.encode() == %s" % '▲'.encode())
# We *decode* bytes -> characters (utf-8 is the default)
print("b'\\xe2\\x96\\xb2'.decode('utf') == %s" % b'\xe2\x96\xb2'.decode('utf'))
print("b'\\xe2\\x96\\xb2'.decode() == %s" % b'\xe2\x96\xb2'.decode())

# Difference between bytes() and bytearray()
s = b'cake'
try:
    s[0] = b'f'
except TypeError:
    print("Notice that a bytes object is immutable")

b = bytearray(s)
b[0] = ord('f')
b[2] = 0x63
print(b)
s = bytes(b)
