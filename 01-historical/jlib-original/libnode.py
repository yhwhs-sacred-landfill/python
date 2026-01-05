#!/usr/bin/python3

# bisect.insort(l, 3)

import os
import random as R

__DEBUG__ = int(os.environ.setdefault('DEBUG', '0'))

def debug(*args, **kwargs):
    print(*args, **kwargs) if (__DEBUG__ > 0) else None

def debug_verbose(*args, **kwargs):
    print(*args, **kwargs) if (__DEBUG__ > 1) else None


class _Testable:

    """Abstract base class for testing the classes below"""
    from abc import abstractmethod

    def __genelements__(i):
        """Generate node elements to be used in a class-wide test"""
        return R.randint(-i, i)*R.random()

    @abstractmethod
    def test(self):
        pass

    @classmethod
    def Test(cls, numtests = 100):
        """Create numtests-many random instances and test them"""
        debug("[*] Running tests for class %s" % cls.__name__)
        for i in range(numtests):
            cls([cls.__genelements__(i) for _ in range(50)]).test()


class NodesOrdinal(tuple, _Testable):

    __elem_slots__ = ["left", "right", "__frozen__"]

    def __elem_setattr__(self, attr, value):
        if hasattr(self, '__frozen__') and self.__frozen__:
            raise TypeError("Mutability Error, bitch! :D")
        debug_verbose("Setting attribute on not-yet-frozen node!")
        object.__setattr__(self, attr, value)

    """
    A sorted numeric tuple with extra intelligence.
    Only requires its elements to have ordinal structure.
    That is, "less than" should be defined, but other 
    operations (e.g., subtraction, addition, division) need not be.
    """

    def __new__(cls, items = (), node_mutability = None):
        if not items:
            return super().__new__(cls, items)

        if hasattr(items, '__rawitems__'):
            debug_verbose("Making Nodes instance from old instance")
            rawitems            = items.__rawitems__
        else:
            debug_verbose("Making Nodes instance from scratch")
            rawitems = sorted(items)

        # If the user didn't ask for any given type of node mutability,
        # we have to choose what it should be.
        if node_mutability == None:

            # If we're copying an old Nodes instance, use the old value.
            if hasattr(items, '__node_mutability__'):
                node_mutability = items.__node_mutability__

            # If we're making a new Nodes instance, pick a default.
            # Using a simple kwarg for the default wouldn't work, because
            # we need to distinguish a user request of None from
            # no choice at all.
            else:
                node_mutability = 'none'

        # Make sure I don't use "items" after this point,
        # when I'm tired or something.
        del items

        # Now, we make sure all of the elements are of the same type.
        # This isn't necessary, but if it's not true in practice, I
        # probably fucked up, so I want the code to tell me ASAP.
        rawclass = type(rawitems[0])
        for item in rawitems: assert(item.__class__ == rawclass)

        # Then we construct a subclass of this type at runtime (:D)
        # so we can modify the attributes of the elements.
        newdict = {}
        if   node_mutability == 'all':
            pass
        elif node_mutability == 'slots':
            newdict.update(__slots__    = cls.__elem_slots__)
        elif node_mutability == 'none':
            newdict.update(__slots__    = cls.__elem_slots__)
            newdict.update(__setattr__  = cls.__elem_setattr__)
        else:
            raise KeyError("No such kwarg: %s" % node_mutability)

        newclass_name = 'Node_%s' % rawclass.__name__
        newclass = type(newclass_name, (rawclass,), newdict)
        newitems = [newclass(item) for item in rawitems]

        # Now use our parent to make a tuple (or whatever is ahead 
        # of us in the mro list) out of the newnodes.
        # Store all the old information in case we ever need it.
        self = super().__new__(cls, newitems)
        self.__rawclass__        = rawclass
        self.__rawitems__        = super().__new__(cls, rawitems)
        self.__node_mutability__ = node_mutability

        # Link-together all of the items
        for l,r in zip(self[:-1], self[1:]):
            l.right = r
            r.left  = l
        self[0].left    = None
        self[-1].right  = None

        for node in self:
            node.__frozen__ = True

        return self

    def clone(self):
        # Not technically needed, since I handle this in __new__
        return type(self)(self)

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
        """Returns the left and right neighbor nodes to a number x"""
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


class NodesMetric(NodesOrdinal):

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
    def igaps(self):
        return (pair[1]-pair[0] for pair in self.ipairs)

    @property
    def gaps(self):
        return list(self.igaps)

    @property
    def means(self):
        return [(0.5)*(l+r) for l,r in self.pairs]

    def bestnode(self, x):
        """Returns the closest node to a number x"""
        return min(self.buddies(x), key = lambda b: abs(b - x))

    # For tests and assertions
    def test(self):
        """Test an instance: crash unless all assumptions are true"""
        super().test()
        assert(all([self.bestnode(x) == x for x in self]))
        assert(all([gap >= 0 for gap in self.igaps]))
        assert(len(self.gaps) == len(self.pairs))


class NodesScalar(NodesMetric):

    """
    Like NodesMetric, but defines operations related to relative error.
    Since defining the relative error operations requires division,
    this class is mostly useful for the evolvability paper I'm writing, 
    and not much in the broader context of other programming I might do.
    Most of the dirtiness of scientific computing (as opposed to the
    nicer world of programming more generally) is the emphasis on 
    floating point numbers, which brings with it all sorts of horrible
    inelegance. As such, segregate this class from the others.
    """

    def re(self, x):
        if self.describe(x) != 0:
            print("Warning, calculating nodes.re(x) for x not in range!")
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
    nodes_fluffy  = Nodes(nodes_default, 'all')
    nodes_medium  = Nodes(nodes_default, 'slots')
    nodes_badass  = Nodes(nodes_default, 'none')
    nodes_cloned  = Nodes(nodes_default)

    # Note: "failure" doesn't mean that the test failed,
    # it means that we failed to set the attribute, as expected.
    expected = {
        ("fluffy", "left") : "success",
        ("fluffy", "xxxx") : "success",
        ("medium", "left") : "success",
        ("medium", "xxxx") : "failure",
        ("badass", "left") : "failure",
        ("badass", "xxxx") : "failure",
        ("cloned", "left") : "failure",
        ("cloned", "xxxx") : "failure",
    }

    for style in ["fluffy", "medium", "badass", "cloned"]:
        for attr in ["left", "xxxx"]:
            nodes = locals()['nodes_%s' % style]
            node  = nodes[0]
            try:        setattr(node, attr, 'whatever')
            except:     result = "failure"
            else:       result = "success"
            finally:
                if not result == expected[(style, attr)]:
                    raise Exception("Failed: %s, %s" % (style, attr))
                debug("[+] style %s, %s (%s)" % (style, result, attr))
    debug("[*] All tests passed!")

test_all()
example = NodesMetric([3.4, 0.1, 42.69, 8.8, 8.7, 8.8])
