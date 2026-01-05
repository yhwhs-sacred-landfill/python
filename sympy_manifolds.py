#!/usr/bin/python3

"""
    Differential Geometry in Python

    https://docs.sympy.org/latest/modules/diffgeom.html
"""

import sympy

from sympy import Function
from sympy import symbols, sin, cos, pi
from sympy.simplify import simplify
from sympy.diffgeom import Manifold, Patch, CoordSystem, Point


r, theta = symbols('r, theta')
x, y = symbols('x, y')
m = Manifold('M', 2)
patch = Patch('P', m)
assert patch in m.patches

rect = CoordSystem('rect', patch)
polar = CoordSystem('polar', patch)
assert rect in patch.coord_systems

# same as above, but name the coordinates
rect = CoordSystem('rect', patch, names = ['x', 'y'])
polar = CoordSystem('polar', patch, names = ['r', 'theta'])
assert rect in patch.coord_systems

# define how two coordinate systems relate
polar.connect_to(rect, [r, theta], [r*cos(theta), r*sin(theta)])

polar.coord_tuple_transform_to(rect, [0, 2]) # (r = 0, theta = 2) is (x = 0, y = 0) in cartesian.
polar.coord_tuple_transform_to(rect, [2, pi/2])
rect.coord_tuple_transform_to(polar, [1, 1]).applyfunc(simplify) # this is amazing

jacobian = polar.jacobian(rect, [r, theta])

p = polar.point([1, 3*pi/4])
rect.point_to_coords(p)

# Define a basis scalar field (i.e. a coordinate function),
# that takes a point and returns its coordinates.
# It is an instance of BaseScalarField.
rect.coord_function(0)(p)
rect.coord_function(1)(p)

# Define a basis vector field (i.e. a unit vector field along the coordinate line).
# Vectors are also differential operators on scalar fields.
# It is an instance of BaseVectorField.
v_x = rect.base_vector(0)
v_y = rect.base_vector(1)
x = rect.coord_function(0)
y = rect.coord_function(1)
assert v_x(x) == 1
assert v_x(y) == 0
assert v_y(x) == 0
assert v_y(y) == 1
assert v_x(x**2) == 2*x
assert v_x(v_x(x)) == 0
assert v_x(v_y(x**2 * y**2)) == 4*x*y

# Define a basis oneform field.
dx = rect.base_oneform(0)
dy = rect.base_oneform(1)
vec_field = (+y)*v_x + (-x)*v_y
assert dx(v_x) == 1
assert dx(vec_field) == +y
assert dy(vec_field) == -x

# If you provide a list of names for the coordinates, the fields will print nicely:

# without any names provided
x, v_x, dx # (rect_0, e_rect_0, drect_0)

# with names provided
rect = CoordSystem('rect', patch, ['x', 'y'])
rect.coord_function(0), rect.base_vector(0), rect.base_oneform(0) # (x, e_x, dx)

# wedge products!
from sympy.diffgeom.rn import R2
from sympy.diffgeom import WedgeProduct
e_x, e_y = R2.e_x, R2.e_y
dx, dy = R2.dx, R2.dy

WedgeProduct(R2.dx, R2.dy)(R2.e_x, R2.e_y)
WedgeProduct(R2.dx, R2.dy)(R2.e_y, R2.e_x)
WedgeProduct(R2.dy, R2.dx)(R2.e_x, R2.e_y)
WedgeProduct(R2.dy, R2.dx)(R2.e_y, R2.e_x)

a, b, c, d = symbols('a, b, c, d')
v1 = a*R2.e_x + b*R2.e_y
v2 = c*R2.e_x + d*R2.e_y

df_1 = a*dx - b*dy
df_2 = d*dx - c*dy

WedgeProduct(df_1, df_2)(v1, v2)

# Exterior Derivative!
from sympy.diffgeom import Differential

# Lie bracket!
from sympy import pprint
from sympy.diffgeom import Commutator

g = Function('g')
s_field = g(R2.x, R2.y)
dg = Differential(s_field)
pprint(dg)
pprint(dg(e_x))
pprint(dg(e_y))
Differential(dg) # exact forms are closed

# Tensor Product!
from sympy.diffgeom import TensorProduct
TensorProduct(R2.dx, R2.dy)(R2.e_x, R2.e_y)
TensorProduct(R2.dx, R2.e_x)(R2.e_x)

F = Function('f')
f = F(x, y)

v1, v2, u1, u2 = symbols('v1, v2, u1, u2')
a1, a2, b1, b2 = symbols('a1, a2, b1, b2')

U = u1*e_x + u2*e_y
V = v1*e_x + v2*e_y

A = a1*dx + a2*dy
B = b1*dx + b2*dy

inventing_wedge_products_1 = TensorProduct(dx, dy)(U, V) - TensorProduct(dy, dx)(U, V)

# The full expression for the wedge product of two arbitrary one forms acting on two arbitrary vectors.
inventing_wedge_products = TensorProduct(A, B)(U, V) - TensorProduct(B, A)(U, V)

symmetrized_tensor_product = TensorProduct(A, B)(U, V) - TensorProduct(B, A)(U, V)
wedge_product = WedgeProduct(A, B)(U, V)
assert symmetrized_tensor_product == wedge_product

