#!/usr/bin/python3

A = type('A', (), dict(a = 'yo',    x = 'x->A'))
B = type('B', (), dict(b = 'mama',  x = 'x->B', y = 'y->B'))
C = type('C', (), dict(c = 'fat',   x = 'x->C', y = 'y->C', z = 'z->C'))

class Fucked(A,B,C):
    x = 'x->Me'
    def __init__(self):
        print(self.x)
        print(super().x)
        print(super(A, self).x)
        print(super(B, self).x)

        print(self.y)
        print(self.z)

o = Fucked()
print()

# Diamond diagram
O = type('O', (),   dict(x = 'x->O'))
L = type('L', (O,), dict(x = 'x->L'))
R = type('R', (O,), dict(x = 'x->R'))

class C(L,R):
    x = 'x->Me'
    def __init__(self):
        print("self.x:           %s" % self.x)
        print("super().x:        %s" % super().x)
        print("super(C, self).x: %s" % super(C, self).x)
        print("super(L, self).x: %s" % super(L, self).x)
        print("super(R, self).x: %s" % super(R, self).x)

d = C()

