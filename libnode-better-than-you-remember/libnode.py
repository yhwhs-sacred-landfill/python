#!/usr/bin/python3

import os, sys
import random as R
import functools

__DEBUG__ = int(os.environ.setdefault('DEBUG', '0'))

def debug(*args, **kwargs):
    if (__DEBUG__ > 0): print(*args, **kwargs)


# Yes, this is indeed weird. 
# See comments inside NodesOrdinal class below for why we're doing this.
# It has to do with some very obscure corners of python.
clsfmt = """
class dynamic_{0}_subclass({0}):

    @property
    def left(self):  return self._left

    @property
    def right(self): return self._right

    @property
    def left(self):  return self._left

    @property
    def right(self): return self._right

    @property
    def ldist(self):
        return abs(self - self.left)

    @property
    def rdist(self):
        return abs(self - self.right)

    def dist(self, x):
        return abs(self - x)

    def re(self, x):
        if (x == self): return 0
        return abs(x - self) / x

    # Runtime "subclassing", like a crazy person:
    if not hasattr({0}, '__sub__'):
        del ldist, rdist, dist

    if not issubclass({0}, float):
        del re
"""

class NodesOrdinal(tuple):

    """
    A sorted numeric tuple with extra intelligence.
    Only requires its elements to have ordinal structure.
    That is, "less than" should be defined, but other 
    operations (e.g., subtraction, addition, division) need not be.
    """

    def __new__(cls, items):

        if not hasattr(items, '__rawitems__'):
            rawitems = tuple(sorted(items))
        else:
            rawitems = items.__rawitems__

        # First, make sure all of the elements are of the same type.
        # This isn't necessary, but if it's not true in practice, I
        # probably fucked up, so I want the code to tell me ASAP.
        rawtypes = {type(item) for item in rawitems}
        assert(len(rawtypes) == 1)
        rawclass = rawtypes.pop()

        # EXPLANATION OF THE INSANITY ABOVE
        # Python needs class definitions to be in the global namespace 
        # in order to pickle them, which is needed for passing them
        # between processes when we're running in parallel.
        # However, we want to make a new class at runtime that is
        # a subclass of *whatever element type* was contained in
        # the iterator we got passed. So be it! We'll do some 
        # metaprogramming magic, and exec the class definition as a 
        # string in the global namespace, thus *both* defining it at
        # runtime, *and* making it exist at the top level without knowing
        # its base class in advance. Goddamn I love programming :D
        # 
        # EXTRA NOTE: The selection code is currently memory bound, 
        # so parallelism actually slows us down rather than speeding us 
        # up. Still, I wanted to see if I could make this silliness 
        # work. It wasn't as hard as I expected!
        base = rawclass.__name__
        exec(clsfmt.format(base), globals())    # Magic time
        elemcls   = globals()["dynamic_%s_subclass" % base]
        newitems  = [elemcls(item) for item in rawitems]

        # Now use our parent to make a tuple (or whatever is ahead 
        # of us in the mro list) out of the newnodes.
        # Store all the old information in case we ever need it.
        self = super().__new__(cls, newitems)
        self.__rawclass__ = rawclass
        self.__rawitems__ = rawitems

        # Link the items together, so they know about their neighbors.
        for l,r in zip(self[:-1], self[1:]):
            l._right, r._left = r, l
        self[0]._left    = None
        self[-1]._right  = None

        return self

    def clone(self):
        return type(self)(self)

    @property
    def skeleton(self):
        return map(self.__rawclass__, self)

    @property
    def ipairs(self):
        return zip(self[:-1], self[1:])

    @property
    def pairs(self):
        return list(self.ipairs)

    @property
    def min(self):
        return self[0]

    @property
    def max(self):
        return self[-1]

    @property
    def inner(self):
        return self[1:-1]

    def buddies(self, x):
        """Returns the left and right neighbor nodes to a value x"""
        if x < self.min: return 2*(self.min,)
        if x > self.max: return 2*(self.max,)
        if x in self:    return 2*(x,)
        return next((l,r) for l,r in self.ipairs if l < x < r)

    def describe(self, x):
        if x < self.min: return -1
        if x > self.max: return +1
        return  0

    def test(self):
        """Test an instance: crash unless all assumptions are true"""
        assert(self == tuple(sorted(self)))
        assert(all([n.left <= n <= n.right for n in self.inner]))

    def __genelements__(i):
        """Generate node elements to be used in a class-wide test"""
        return R.randint(-i, i)*R.random()

    @classmethod
    def Test(cls, numtests = 100):
        """Create numtests-many random instances and test them"""
        debug("[*] Running tests for class %s" % cls.__name__)
        for i in range(numtests):
            cls([cls.__genelements__(i) for _ in range(50)]).test()


class NodesMetric(NodesOrdinal):

    """
    Like NodesOrdinal, but gains extra intelligence by requiring its
    elements to have metric structure. That is, subtraction should
    be defined so that distances make sense, and we also require
    addition for convenience, but other operations (e.g., division) 
    need not be defined.
    """

    @property
    def idiffs(self):
        return (pair[1]-pair[0] for pair in self.ipairs)

    @property
    def diffs(self):
        return list(self.idiffs)

    @property
    def means(self):
        return [(0.5)*(l+r) for l,r in self.pairs]

    def bestnode(self, x):
        """Returns the closest node to a number x"""
        return min(self.buddies(x), key = lambda b: abs(b - x))

    def round(self, n):
        return [round(x,n) for x in self]

    # For tests and assertions
    def test(self):
        """Test an instance: crash unless all assumptions are true"""
        super().test()
        assert(all([self.bestnode(x) == x for x in self]))
        assert(all([diff >= 0 for diff in self.idiffs]))
        assert(len(self.diffs) == len(self.pairs))


class NodesScalar(NodesMetric):

    """
    Like NodesMetric, but defines operations related to relative error.
    Since defining the relative error operations requires division,
    this class is mostly useful for the evolvability paper I'm writing, 
    and not much in the broader context of other programming I might do.
    Most of the dirtiness of scientific computing (as opposed to the
    nicer world of programming more generally) is the emphasis on 
    floating point numbers, which brings with it all sorts of horrible
    inelegance. Segregate this class from the rest as much as possible.
    """

    def re(self, x):
        #if self.describe(x) != 0:
        #    print("Warning, computing nodes.re(x) for x not in range!")
        node = self.bestnode(x)
        if (x == node): return 0
        return abs(x - node) / x

    def res(self, xs):
        return [self.re(x) for x in xs]

    def __genelements__(i):
        return R.randint(0,i)*R.random()

    def test(self):
        """Test an instance: crash unless all assumptions are true"""
        super().test()
        assert(all([self.re(x) == 0 for x in self]))
        assert(all([self.re(x) >= 0 for x in self.means]))


def test_all():
    mylist = [3.4, 0.1, 42.69, 8.8, 8.7, 8.8]

    nodes = NodesOrdinal(mylist)
    nodes.test()
    nodes.Test()

    nodes = NodesMetric(mylist)
    nodes.test()
    nodes.Test()

    nodes = NodesScalar(mylist)
    nodes.test()
    nodes.Test()

    # When we clone a nodes instance, we should get a new copy of
    # everything. Immutability is super important here.
    nodes1 = nodes
    nodes2 = nodes.clone()
    assert(id(nodes1) != id(nodes2))
    for a,b in zip(nodes1, nodes2):
        assert(a == b)
        assert(id(a) != id(b))


    Nodes         = NodesMetric
    nodes_default = Nodes(mylist)
    nodes_cloned  = Nodes(nodes_default)

    # Note: "failure" doesn't mean that the test failed,
    # it means that we failed to set the attribute, as expected.
    expected = {
        ("default", "left"): "failure",
        ("default", "xxxx"): "success",
        ("cloned", "left") : "failure",
        ("cloned", "xxxx") : "success",
    }

    for style in set(pair[0] for pair in expected.keys()):
        for attr in ["left", "xxxx"]:
            nodes = locals()['nodes_%s' % style]
            node  = nodes[0]
            try:    setattr(node, attr, 'GOTCHA')
            except: result = "failure"
            else:   result = "success"
            finally:
                if not result == expected[(style, attr)]:
                    raise Exception("Failed: %s, %s" % (style, attr))
                debug("[+] style %s, %s (%s)" % (style, result, attr))
        debug("[*] Tests for %s passed!" % style)
    debug("[*] All tests passed!")

# if __name__ == "__main__":
__DEBUG__ = 1
test_all()
