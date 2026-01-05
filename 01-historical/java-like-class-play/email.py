#!/usr/bin/python3


class EmailError(Exception): pass

class Email(str):

    _debug = False
    _objs = []

    @classmethod
    def _print(cls, s):
        if cls._debug: print(s)

    @classmethod
    def _register(cls, email):
        cls._objs.append(email)

    @classmethod
    def _is_available(cls, email):
        return email not in cls._objs

    def __init__(self, email):
        from string import ascii_letters, digits
        # Make sure email address only contains allowed characters
        allowed_chars = ascii_letters + digits + '_@.'
        if not all([char in allowed_chars for char in email]):
            raise EmailError("Allowed characters: %s" % allowed_chars)

        # Break email into prefix and suffix
        if email.count('@') != 1:
            raise EmailError("Email must contain exactly one '@'")
        self._email  = email
        self._prefix = email.split('@')[0]
        self._suffix = email.split('@')[1]

        if self._suffix.count('.') != 1:
            raise EmailError("Email suffix must contain exactly one '.'")

        if not self._is_available(email):
            raise EmailError("That name is already taken")

        self._register(email)

        self._print("Successfully created email: %s" % email)

    def get_email(self):
        return self._email

    @classmethod
    def test_suite(cls): return _test_suite(cls)


def _test_suite(cls):
    print("[*] Beginning Test suite for: %s" % cls.__name__)
    old_debug  = cls._debug
    old_objs   = cls._objs[:]
    cls._debug = False
    cls._objs  = []
    __test_instances(cls)
    __test_duplicates(cls)
    cls._debug = old_debug
    cls._objs  = old_objs
    print("")

def __test_instances(cls):
    # See if we can create an email address properly
    try:
        email = Email('letshaveanadventure@gmail.com')
        print("[+] Passed: Initialization test for Email")
    except EmailError: 
        print("[-] Failed: Initialization test for Email")


def __test_duplicates(cls):
    # See if we properly fail on duplicate elements
    try:
        email_one = Email('justinbeebore@gmail.com')
        email_two = Email('justinbeebore@gmail.com')
        print("[-] Failed: Duplicate element test for Email")
    except EmailError:
        print("[+] Passed: Duplicate element test for Email")
