#!/usr/bin/env python3

def a():
    try:
        x = 1/0
    except:
        x = 2
    else:
        x = 3
    finally:
        x = 4
    return x


def b():
    try:
        x = 1/0
    except:
        x = 2
        return x
    else:
        x = 3
    finally:
        x = 4


def c():
    try:
        x = 1/0
        return x
    except:
        x = 2
        return x
    else:
        x = 3
        return x
    finally:
        x = 4
        return x


def d():
    try:
        x = 1/0
    except:
        x = 2
        return x
    else:
        x = 3
    finally:
        x = 4
        print("But that's not the way it happened...")


def f():
    try:
        print('try')
        x = 1/0
    except:
        print('except')
    else:
        print('else')
    finally:
        print('finally')


def g():
    try:
        print('try')
    except:
        print('except')
    else:
        print('else')
    finally:
        print('finally')


d()
