#!/usr/bin/python3

def f(x):
    print("x**2 == %s" % x**2)

def seriouslydothis(f):
    f(val)

def noyoudothis(f):
    seriouslydothis(f)

def dothis(f):
    noyoudothis(f)

val = int(input("Gimmie a number: "))
dothis(f)
