#!/usr/bin/python3


class BooleanWithSafeword:

    def __init__(self, safeword):
        self.safeword = safeword
        self.true = True

    def send(self, msg):
        import re
        if re.match(f'.*[^a-z]?{self.safeword}[^a-z]?.*', msg, re.I):
            print(f"Loud and clear. Let's stop and snuggle.")
            self.true = False

    def __bool__(self):
        return self.true

o = BooleanWithSafeword('blue dolphin')

n = 1

while o:

    print(f"On loop {n}")
    n += 1

    if n % 3 == 0:
        o.send(f"No!")

    if n % 7 == 0:
        o.send(f"Stop!")

    if n % 9 == 0:
        o.send(f"Someone help!")

    if n % 13 == 0:
        o.send(f"I do not consent to this number.")

    if n % 42 == 0:
        o.send(f"Okay blue dolphin lol.")

