#!/usr/bin/python3

# This is the original "general" version of libnode
# I wrote for my ressurected version of the weber project.
# However, things get a bit hairy due to making the library
# *much* more general than is needed for that project, so I'll
# preserve the pure and crazy version here, and simplify the
# code used in the weber project itself.


import os, sys
import random as R
import functools

__DEBUG__ = int(os.environ.setdefault('DEBUG', '0'))

def debug(*args, **kwargs):
    if (__DEBUG__ > 0): print(*args, **kwargs)

def debug_verbose(*args, **kwargs):
    if (__DEBUG__ > 1): print(*args, **kwargs)


class Testable:

    """Abstract base class for testing the classes below"""
    from abc import abstractmethod

    @abstractmethod
    def __genelements__(i):
        """Generate node elements to be used in a class-wide test"""
        pass

    @abstractmethod
    def test(self):
        pass

    @classmethod
    def Test(cls, numtests = 100):
        """Create numtests-many random instances and test them"""
        debug("[*] Running tests for class %s" % cls.__name__)
        for i in range(numtests):
            cls([cls.__genelements__(i) for _ in range(50)]).test()



def link_elements(elements):
    # Link the items together, so they know about their neighbors.
    for l,r in zip(elements[:-1], elements[1:]):
        l.right = r
        r.left  = l
    elements[0].left    = None
    elements[-1].right  = None

    for node in elements:
        # This can be anything. We use a hasattr test.
        try:    node.__frozen__ = True
        except: pass
    return elements

def no_setattr(self, attr, value, noisy):
    if hasattr(self, '__frozen__'):
        if attr in self.__slots__:
            if noisy: raise TypeError("Mutability Error")
            else:     return
        else: raise TypeError("Slots Error")
    object.__setattr__(self, attr, value)

no_setattr_silent = functools.partialmethod(no_setattr, noisy = False)
no_setattr_noisy  = functools.partialmethod(no_setattr, noisy = True)

partially_immutable_slots = ["left", "right"]
totally_immutable_slots   = ["left", "right", "__frozen__"]

class nodeordinal(float):
    __slots__       = totally_immutable_slots
    __postproc__    = link_elements
    __setattr__     = no_setattr_silent

class nodemetric(nodeordinal):
    __slots__       = totally_immutable_slots

    @property
    def ldist(self):
        return abs(self - self.left)

    @property
    def rdist(self):
        return abs(self - self.right)

    def dist(self, x):
        return abs(self - x)

class nodescalar(nodemetric):
    __slots__       = totally_immutable_slots

    def re(self, x):
        if (x == self): return 0
        return abs(x - self) / x


class NodesOrdinal(tuple, Testable):

    elemcls = nodeordinal

    """
    A sorted numeric tuple with extra intelligence.
    Only requires its elements to have ordinal structure.
    That is, "less than" should be defined, but other 
    operations (e.g., subtraction, addition, division) need not be.
    """

    def __new__(cls, items = (), elemcls = None):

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

        # Make sure I don't use "items" after this point,
        # when I'm tired or something.
        del items

        # If the user didn't pass-in a class, use the default.
        # Otherwise, use the class they asked us to use.
        if not elemcls: elemcls = cls.elemcls
        newitems  = [elemcls(item) for item in rawitems]

        # Now use our parent to make a tuple (or whatever is ahead 
        # of us in the mro list) out of the newnodes.
        # Store all the old information in case we ever need it.
        self = super().__new__(cls, newitems)
        self.__rawclass__        = rawclass
        self.__rawitems__        = rawitems

        if hasattr(elemcls, '__postproc__'):
            self = elemcls.__postproc__(self)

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
        super().test()
        assert(self == tuple(sorted(self)))
        assert(all([n.left <= n <= n.right for n in self.inner]))

    def __genelements__(i):
        """Generate node elements to be used in a class-wide test"""
        return R.randint(-i, i)*R.random()


class NodesMetric(NodesOrdinal):

    elemcls = nodemetric

    """
    Like NodesOrdinal, but gains extra intelligence by requiring its
    elements to have metric structure. That is, subtraction should
    be defined so that distances make sense, and we also require
    addition for convenience, but other operations (e.g., division) 
    need not be defined.
    """

    def __new__(cls, *args, **kwargs):
        for item in args[0]:
            assert(hasattr(item, '__sub__'))
        return super().__new__(cls, *args, **kwargs)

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

    elemcls = nodescalar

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


    class fluffynode(float):
        __postproc__    = link_elements

    class slotsynode(float):
        __slots__       = partially_immutable_slots
        __postproc__    = link_elements

    class badassnode(float):
        __slots__       = totally_immutable_slots
        __postproc__    = link_elements
        __setattr__     = no_setattr_noisy

    class defaultnode(float):
        __slots__       = totally_immutable_slots
        __postproc__    = link_elements
        __setattr__     = no_setattr_silent

    Nodes         = NodesMetric
    nodes_default = Nodes(mylist, elemcls = defaultnode)
    nodes_fluffy  = Nodes(mylist, elemcls = fluffynode)
    nodes_slotsy  = Nodes(mylist, elemcls = slotsynode)
    nodes_badass  = Nodes(mylist, elemcls = badassnode)
    nodes_cloned  = Nodes(nodes_default)

    # Note: "failure" doesn't mean that the test failed,
    # it means that we failed to set the attribute, as expected.
    expected = {
        ("fluffy", "left") : "success",
        ("fluffy", "xxxx") : "success",
        ("slotsy", "left") : "success",
        ("slotsy", "xxxx") : "failure",
        ("badass", "left") : "failure",
        ("badass", "xxxx") : "failure",
        ("default", "left"): "tricked", # setattr_silent does nothing
        ("default", "xxxx"): "failure", # setattr_silent raises exception
        ("cloned", "left") : "tricked", # same as default, by cloning
        ("cloned", "xxxx") : "failure", # same as default, by cloning
    }

    for style in set(pair[0] for pair in expected.keys()):
        for attr in ["left", "xxxx"]:
            nodes = locals()['nodes_%s' % style]
            node  = nodes[0]
            try:
                setattr(node, attr, 'GOTCHA')
            except:
                result = "failure"
            else:
                if hasattr(node,attr) and getattr(node,attr) == 'GOTCHA':
                    result = "success"
                else:
                    result = "tricked"
            finally:
                if not result == expected[(style, attr)]:
                    raise Exception("Failed: %s, %s" % (style, attr))
                debug("[+] style %s, %s (%s)" % (style, result, attr))
        print("[*] Tests for %s passed!" % style)
    debug("[*] All tests passed!")

# if __name__ == "__main__":
__DEBUG__ = 1
test_all()

# For interactive import *'s
example = NodesMetric([3.4, 0.1, 42.69, 8.8, 8.7, 8.8])
