#!/usr/bin/python3

from collections import Iterable
from collections import namedtuple
import numpy as np

Point = namedtuple('Point', ['x', 'y'])

class Line:

    def __init__(self, slope = None, y0 = None, x0 = None, p1 = None, p2 = None):
        params = [slope, x0, y0, p1, p2]

        nones = params.count(None)

        if   nones < (len(params) - 2): raise ValueError("Requested line is over-constrained.")
        elif nones > (len(params) - 2): raise ValueError("Requested line is under-constrained.")

        # A point here is a 2-tuple.
        # We'll check the arguments passed and try to build a list of two points.
        # If we get exactly two points, we can then build the line.
        # If we get more or less than two, then tell the user they messed up.
        points = []

        if p1 is not None:
            points.append(Point(*p1))
        if p2 is not None:
            points.append(Point(*p2))
        if x0 is not None:
            points.append(Point(x0,0))
        if y0 is not None:
            points.append(Point(0,y0))

        if len(points) == 2:
            assert slope is None, "Slope should be None. Fix your code."
            P, Q = points[0], points[1]
            self.slope = (Q.y - P.y) / (Q.x - P.x)

            # We can compute the x intercept in two ways, but they should give the same results
            assert abs( (Q.y - self.slope*(Q.x)) - (P.y - self.slope*(P.x)) ) < 1e-8
            self.x0 = P.x - (1/self.slope)*P.y

            # We can compute the y intercept in two ways, but they should give the same results
            assert abs( (Q.y - (self.slope)*(Q.x)) - (P.y - (self.slope)*(P.x)) ) < 1e-8
            self.y0 = P.y - (self.slope)*(P.x)

        else:
            assert slope is not None, "Slope shouldn't be None. Fix your code."
            assert len(points) == 1, "Length of points should be 1 here. Fix your code."
            P = points[0]
            self.slope = slope
            self.x0 = P.x - (1/self.slope)*P.y
            self.y0 = P.y - (self.slope)*(P.x)

    # @G
    def __call__(self, x = None, y = None):

        if isinstance(x, Iterable):
            return [self(item) for item in x]

        # The older code, to just call ourselves as a line with one input
        nones = [x, y].count(None)
        if nones != 1: raise ValueError("Must specify x XOR y.")
        if x is None:
            return (y - self.y0) / (self.slope)
        elif y is None:
            return (self.slope * x) + self.y0
        else:
            raise Exception("Impossible code path found. Fix your code.")

    def __repr__(self):
        classname = self.__class__.__name__
        return "{0}(x0 = {1}, y0 = {2}, slope = {3})".format(classname, self.x0, self.y0, self.slope)

    def __eq__(self, other):
        s1 = self.slope
        s2 = other.slope
        x1 = self(x = 0)
        x2 = other(x = 0)
        y1 = self(y = 0)
        y2 = other(y = 0)
        equal_slopes = s1 == s2
        equal_x_ints = x1 == x2
        equal_y_ints = y1 == y2
        equals = [equal_slopes, equal_x_ints, equal_y_ints].count(True)
        if equals == 3:
            assert hash(self) == hash(other)
            return True
        if equals == 2:
            raise ValueError("Probable IEEE floating point fuckery. Be very afraid.")
        else:
            # eps determines how paranoid we want to be. let's be *very* paranoid for now.
            eps = 1e-1
            if 0 < abs(s1-s2) < eps:
                print(f"Dangerously close slopes for non-equal lines. {s1} =/= {s2}")
            if 0 < abs(x1-x2) < eps:
                print(f"Dangerously close x-ints for non-equal lines. {x1} =/= {x2}")
            if 0 < abs(y1-y2) < eps:
                print(f"Dangerously close y-ints for non-equal lines: {y1} =/= {y2}")
            assert hash(self) != hash(other)
            return False

    def __hash__(self):
        return hash((self.slope, self.x0, self.y0))

    # @G :: Seems @GS, but really just lazy @G
    @property
    def inverse(self):
        try:
            return self._inverse
        except:
            self._inverse = self.__class__(slope = self.slope**(-1), y0 = self.x0)
            return self._inverse

    # @G :: line -> bool
    def intersects_once(self, other):
        return self.slope != other.slope

    def intersects_everywhere(self, other):
        equal_slopes = (self.slope == other.slope)
        equal_x0     = (self.x0 == other.x0)
        equal_y0     = (self.y0 == other.y0)
        assert (equal_slopes and equal_y0) == (equal_slopes and equal_x0)
        return equal_slopes and equal_y0

    def intersects_nowhere(self, other):
        equal_slopes = (self.slope == other.slope)
        equal_x0     = (self.x0 == other.x0)
        equal_y0     = (self.y0 == other.y0)
        return equal_slopes and not equal_y0

    # @G :: line -> (tuple || bool)
    def intersection(self, other):
        if self.intersects_everywhere(other): return True
        elif self.intersects_nowhere(other): return False
        assert self.intersects_once(other)
        s1, y1 = (self.slope, self.y0)
        s2, y2 = (other.slope, other.y0)
        x = -(y2 - y1)/(s2 - s1)
        y = y2 - s2*((y2 - y1)/(s2 - s1))
        return Point(x, y)   # lines are generic: intersect at a unique point

    # @G :: [lines] -> [tuples]
    def intersections(self, others):
        intersections = [self.intersection(p) for p in others if self.intersects_once(p)]
        return sorted(set(intersections))

    # returns a list of tuples of evenly spaced points on the line
    def intervals(self, numpoints = 5, include_extremes = True):
        if include_extremes == True:
            N = numpoints
            xs = list(np.arange(0, self.x0, self.x0/(N - 1))) + [self.x0]
        elif include_extremes == False:
            N = numpoints + 2 # add extremes
            xs = list(np.arange(0, self.x0, self.x0/(N - 1))) + [self.x0]
            xs = xs[1:-1]     # exclude extremes
        else:
            raise ValueError("Fix your code, dummy.")

        ys = [self(x) for x in xs]

        return [Point(*p) for p in zip(xs, ys)]


    @classmethod
    def test(cls):
        line = cls(p2 = (4,4), p1 = (5,5))
        assert line.x0 == line.y0 == 0
        assert line.slope == 1

        line = cls(slope = -5, p2 = (50, 100))
        assert line.x0 == 70
        assert line.y0 == 350
        assert line(y = 100) == 50

        assert Line(5,0)(3) == 15
        assert Line(y0 = 100, slope = -5)(20) == 0

        line1 = cls(slope = 5, y0 = 0)
        line2 = cls(slope = 5, y0 = 1)
        assert line1.intersects_nowhere(line2)
        assert line2.intersects_nowhere(line1)

        line1 = cls(slope = 6.0, y0 = 5.0)
        line2 = cls(slope = 6, y0 = 5)
        assert line1.intersects_everywhere(line2)
        assert line2.intersects_everywhere(line1)


        should_fail = [
            "Line()",
            "Line(x0 = 1)",
            "Line(p1 = (2,2))",
            "Line(slope = 5)",
            "Line(x0 = 0, y0 = 0, slope = 0)",
        ]

        should_pass = [
            "Line(1,1)",
            "Line(x0 = 1, y0 = 1)",
            "Line(p1 = (3,-4), p2 = (0,+0))",
            "Line(slope = -0.01234, y0 = 999999)",
            "Line(5,0)(3)",
        ]

        for expression in should_fail:
            try:     eval(expression)
            except:  exception_happened = True
            else:    exception_happened = False
            finally: assert exception_happened, "Invalid expression didn't raise an exception."

        for expression in should_pass:
            try:     eval(expression)
            except:  exception_happened = True
            else:    exception_happened = False
            finally: assert not exception_happened, "Valid expression raised an exception."


Line.test()
