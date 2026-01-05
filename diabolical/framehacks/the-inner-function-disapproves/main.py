#!/usr/bin/env python3

from some_library import what

def F(x = 42):
    a = 1
    b = 2
    print("Begin calling what.")
    what()
    print("End calling what.")
    c = 3
    d = 4
    e = 5
    f = 6


def G():
    g1 = 10
    F()
    g2 = 20
    print("Get ready...")
    fuck = 69
    print("You should never see this.")


def H():
    h1 = 100
    G()
    h2 = 200


H()
