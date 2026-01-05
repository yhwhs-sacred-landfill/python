from greenlet import greenlet

def test(n):
    s = n
    while True:
        print(n)
        if n <= 1:
            return s
        n = gsubs.switch(n)
        s = s * n

def subs(n):
    while True:
        n -= 1
        gtest.switch(n)

gtest = greenlet(test)
gsubs = greenlet(subs)
factorial = gtest.switch(10)
print(factorial)
