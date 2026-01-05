class Maybe:

    """ The Maybe Monad """

    def __init__(self, value, failed=False):
        self._value = value
        self._failed = failed

    def value(self):
        return self._value

    def failed(self):
        return self._failed

    def __repr__(self):
        clsname = self.__class__.__name__
        return f"{clsname}(value={self._value}, failed={self._failed})"

    def pipe(self, f):
        if self.failed():
            return self
        try:
            value = f(self.value())
            failed = None
        except Exception as e:
            value = None
            failed = e
        return self.__class__(value, failed)

def square(x): return x**2
def bigger(x): return x + 100
def risky(x):  return x/0
def final(x):  return x//2

a = Maybe(4).pipe(square).pipe(bigger).pipe(risky)
b = Maybe(4).pipe(square).pipe(bigger).pipe(final)
