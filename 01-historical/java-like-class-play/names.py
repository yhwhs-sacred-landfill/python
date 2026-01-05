#!/usr/bin/python3

# Programming like a wingbat Java programmer, for no particular reason

class Name(str):

    from string import ascii_letters as allowed_chars

    def __init__(self, name):
        if not name:
            raise ValueError("First Name cannot be empty")
        if not all([char in self.allowed_chars for char in name]):
            raise ValueError("Allowed characters: " + self.allowed_chars)
        self._name = name.capitalize()

    def __str__(self):  return self._name
    def __repr__(self): return self._name
    def __eq__(self, other):
        return str.__eq__(self._name.lower(), other.lower())

    @classmethod
    def test_suite(cls): return _test_suite(cls)

class FirstName(Name): pass
class LastName(Name):  allowed_chars = "-'" + Name.allowed_chars



def _test_suite(cls):
    print("[*] Beginning Test suite for: %s" % cls.__name__)

    # Testing how string comparison works on instances.
    nm = Name('jason')
    if (nm == 'jason') and (nm == 'Jason') and not (nm == 'dave'):
        print("[+] Passed: String comparison test")
    else: 
        print("[-] Failed: String comparison test")


    # Testing whether instance checking works as expected
    nm = Name('socrates')
    fn = FirstName('winston')
    ln = LastName('hitler')
    if  isinstance(fn, Name) and isinstance(fn, FirstName)  \
    and isinstance(ln, Name) and isinstance(ln, LastName)   \
    and not isinstance(nm, (FirstName, LastName))           \
    and isinstance(nm, Name):
        print("[+] Passed: Subclass test for %s" % cls.__name__)
    else:
        print("[-] Failed: Subclass test for %s" % cls.__name__)

    # Testing how invalid characters are handled
    try:
        nm = Name("swordy-o'binglestein")
        print("[-] Failed: Invalid chars test for %s" % cls.__name__)
    except ValueError:
        print("[+] Passed: Invalid chars test for %s" % cls.__name__)

    try:
        nm = FirstName("swordy-o'binglestein")
        print("[-] Failed: Invalid chars test for FirstName")
    except ValueError:
        print("[+] Passed: Invalid chars test for FirstName")

    try:
        nm = LastName("swordy-o'binglestein")
        print("[+] Passed: Invalid chars test for LastName")
    except ValueError:
        print("[-] Failed: Invalid chars test for LastName")

    print("")
