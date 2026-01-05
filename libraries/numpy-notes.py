#!/usr/bin/env python

import numpy as np

# Make an array
a = np.array( [[1,4,5,8], [5,6,9,8], [3,4,9,1]] )
    # Two ways of making an array of floats
    # a = np.array( [[1,4,5,8], [5,6,9,8], [3,4,9,1]], float)
    # a = np.array( [[1,4,5,8], [5,6,9,8], [3,4,9,1.]])

>>> a
array([[1, 4, 5, 8],
       [5, 6, 9, 8],
       [3, 4, 9, 1]])

# Transpose it
a.transpose()
a.T     # This is shorthand for a.transpose()

# Sum rows or columns
>>> a.sum(0)
array([ 9, 14, 23, 17])

>>> a.sum(1)
array([18, 28, 17])

# Size and dimensions
>>> a.shape
(3, 4)

>>> a.dtype
dtype('int64')

>>> a.size
12

# Is it an element?
>>> 2 in a
False

>>> 3 in a
True

# Reshaping
>>> b = np.array(range(10))
array([0, 1, 2, 3, 4, 5, 6, 7, 8, 9])

>>> b = b.reshape((5,2))
array([[0, 1],
       [2, 3],
       [4, 5],
       [6, 7],
       [8, 9]])

>>> b = b.reshape((2,5))
array([[0, 1, 2, 3, 4],
       [5, 6, 7, 8, 9]])

# Copying arrays: Same as in standard Python
>>> a = np.array([1,2,3])
>>> b = a; c = a.copy(); a[0] = 0;
>>> a
array([0, 2, 3])
>>> b
array([0, 2, 3])
>>> c
array([1, 2, 3])

# Flatten arrays
>>> a = np.array([[1,2,3],[4,5,6]])
>>> a.flatten()
array([1, 2, 3, 4, 5, 6])

# Concatenate arrays

# Concatenate one dimensional arrays
>>> a = np.array([1,2]); b = np.array([3,4,5,6]); c = np.array([7,8,9], float)
>>> np.concatenate((a,b,c))
array([ 1.,  2.,  3.,  4.,  5.,  6.,  7.,  8.,  9.])

# Concatenate two dimensional arrays: Default is along 1st dimension
>>> a = np.array([[1, 2], [3, 4]]); b = np.array([[5, 6], [7,8]], float); 
>>> np.concatenate((a,b))
array([[ 1.,  2.],
       [ 3.,  4.],
       [ 5.,  6.],
       [ 7.,  8.]])

>>> np.concatenate((a,b), axis=0)
array([[ 1.,  2.],
       [ 3.,  4.],
       [ 5.,  6.],
       [ 7.,  8.]])

>>> np.concatenate((a,b), axis=1)
array([[ 1.,  2.,  5.,  6.],
       [ 3.,  4.,  7.,  8.]])


>>> a = np.array([1, 2, 3], float)
>>> a[:,np.newaxis]
array([[ 1.],
       [ 2.],
       [ 3.]])

# The arange function is similar to range but returns an array
>>> np.arange(5)
array([0, 1, 2, 3, 4])
>>> np.arange(5, dtype=float)
array([ 0., 1., 2., 3., 4.])
>>> np.arange(1, 6, 2, dtype=int)
array([1, 3, 5])

# np.ones & np.zeros
>>> np.ones((2,3), dtype=float)
array([[ 1., 1., 1.],
       [ 1., 1., 1.]])

>>> np.zeros(7, dtype=int)
array([0, 0, 0, 0, 0, 0, 0])

# np.zeros_like & np.ones_like make arrays of same size as an existing one
>>> a = np.array([[1, 2, 3], [4, 5, 6]], float)
>>> np.zeros_like(a)
array([[ 0., 0., 0.],
       [ 0., 0., 0.]])
>>> np.ones_like(a)
array([[ 1., 1., 1.],
       [ 1., 1., 1.]])

# np.identity makes an identity of a given size.
>>> np.identity(4)
array([[ 1.,  0.,  0.,  0.],
       [ 0.,  1.,  0.,  0.],
       [ 0.,  0.,  1.,  0.],
       [ 0.,  0.,  0.,  1.]])

# np.eye does the same, but adding k=i places ones along the ith diagonal.
>>> np.eye(4)
array([[ 1.,  0.,  0.,  0.],
       [ 0.,  1.,  0.,  0.],
       [ 0.,  0.,  1.,  0.],
       [ 0.,  0.,  0.,  1.]])

>>> np.eye(4,k=1)
array([[ 0.,  1.,  0.,  0.],
       [ 0.,  0.,  1.,  0.],
       [ 0.,  0.,  0.,  1.],
       [ 0.,  0.,  0.,  0.]])

# Array mathematics!!! It works like you'd hope in every possible way.
>>> a = np.array([1,2,3], float)
>>> b = np.array([5,2,6], float)

>>> a + b
array([6., 4., 9.])

>>> a – b
array([-4., 0., -3.])

>>> a * b
array([5., 4., 18.])

>>> b / a
array([5., 1., 2.])

>>> a % b
array([1., 0., 3.])

>>> b**a
array([5., 4., 216.])

>>> 3*a + b/2
array([  5. ,   8.5,  12. ])


>>> a = np.array([[1,2], [3,4]], float)
>>> b = np.array([[2,0], [1,3]], float)
>>> a * b
array([[  2.,   0.],
       [  3.,  12.]])

# Errors are thrown if the arrays do not match... sometimes! :D
>>> a = np.array([1,2,3], float)
>>> b = np.array([4,5], float)
>>> a + b
ValueError: shape mismatch: objects cannot be broadcast to a single shape

# But! Arrays that do not match will be "broadcasted" by Python to perform mathematical operations. This often means the smaller array will be repeated as necessary to perform the operation indicated.
>>> a = np.array([1,2,3])
>>> b = np.array([[1,1,1],[2,2,2]])
>>> a + b
array([[2, 3, 4],
       [3, 4, 5]])
>>> a * b
array([[1, 2, 3],
       [2, 4, 6]])
>>> a ** b
array([[1, 2, 3],
       [1, 4, 9]])

# In addition to the standard operators, NumPy offers a large library of common mathematical functions that can be applied elementwise to arrays. Among these are the functions:
abs, sign, sqrt, log, log10, exp, sin, cos, tan, arcsin,
arctan, sinh, cosh, tanh, arcsinh, arccosh, arctanh

# The functions floor, ceil, and rint are exactly what they sound like
>>> np.floor(a)
array([ 1.,  1.,  1.])

>>> np.ceil(a)
array([ 2.,  2.,  2.])

>>> np.rint(a)
array([ 1.,  2.,  2.])

# Mathematical constants
>>> np.e
>>> np.pi

# Array iteration
>>> a = np.array([1, 4, 5], int)
>>> for x in a:
    print x
1
4
5

>>> a = np.array([[1, 4, 5],[6, 4, 9]])
for x in a:
    print x
[1 4 5]
[6 4 9]

for x in a:                        
    for y in x:
        print y
1
4
5
6
4
9

# To loop in the opposite order, just transpose a:
for x in a.T:
    for y in x:
        print y
1
6
4
4
5
9

# Multiple assignment can also be used with array iteration:
>>> a = np.array([[1, 2], [3, 4], [5, 6]], float)
for (x, y) in a:
    print x * y
   
2.0
12.0
30.0

####################################
### Operations on a whole array: ###
####################################
>>> a = np.array([2, 4, 3], float)

# We can use "member functions" of the array object:
>>> a.sum()
9.0
>>> a.prod()
24.0

# Or we can do the same thing with standalone functions in the NumPy module
>>> np.sum(a)
9.0
>>> np.prod(a)
24.0

# Awesome mathematical and statistical operations on arrays!
>>> a = np.array([2, 1, 9], float)
>>> a.mean()
4.0
>>> a.var()
12.666666666666666
>>> a.std()
3.5590260840104371
>>> a.min()
1.0
>>> a.max()
9.0
>>> a.argmin()
1
>>> a.argmax()
2

# All of this works for multidimensional arrays.
# Even better, the functions above take an optional argument "axis" that will perform an operation only along the specified axis.

>>> a = np.array([[0, 2], [3, -1], [3, 5]], float)

>>> a.mean()
2.0

>>> a.mean(axis=0)
array([ 2., 2.])

>>> a.mean(axis=1)
array([ 1., 1., 4.])

>>> a.min(axis=1)
array([ 0., -1., 3.])

>>> a.max(axis=0)
array([ 3., 5.])

# Woooah higher order tensors!
>>> a = np.array([[[1,2], [3,4]], [[8,9], [-1,-7]], [[0,8], [4,4]]], float);

>>> a.shape
(3, 2, 2)

>>> a.mean()
2.9166666666666665

>>> a.mean(axis=2)
array([[ 1.5,  3.5],
       [ 8.5, -4. ],
       [ 4. ,  4. ]])

>>> a.mean(axis=2).mean(axis=1)
array([ 2.5 ,  2.25,  4.  ])

>>> a.mean(axis=(2,1))
array([ 2.5 ,  2.25,  4.  ])

# Like lists, arrays can be sorted
>>> a = np.array([6, 2, 5, -1, 0], float)
>>> sorted(a)                   # Returns a list
[-1.0, 0.0, 2.0, 5.0, 6.0]
>>> a.sort()                    # Modifies the original array.
array([-1.,  0.,  2.,  5.,  6.])

# Values in an array can be "clipped" to within a specified range
# myarray.clip(0, 5) changes values > 5 to 5, and values < 0 to 0.
>>> a = np.array([6, 2, 5, -1, 0], float)
>>> a.clip(0, 5)
array([ 5., 2., 5., 0., 0.])

# Unique elements can be extracted from an array. Always returns a 1-D array.
>>> a = np.array([1, 1, 4, 5, 5, 5, 7], float)
>>> np.unique(a)
array([ 1., 4., 5., 7.])

>>> a = np.array([[1, 1, 4], [5, 5, 7]])
>>> np.unique(a)
array([ 1, 4, 5, 7])

# For two dimensional arrays, the diagonal can be extracted:
>>> a = np.array([[1, 2], [3, 4]], float)
>>> a.diagonal()
array([ 1., 4.])

# Boolean comparisons can be performed on arrays. Returns an array of Booleans.
>>> a = np.array([1, 3, 0], float)
>>> b = np.array([0, 3, 2], float)

>>> a > b
array([ True, False, False], dtype=bool)

>>> a == b
array([False, True, False], dtype=bool)

>>> a <= b
array([False, True, True], dtype=bool)

# The results of a Boolean comparison can be stored in an array:
>>> c = a > b
>>> c
array([ True, False, False], dtype=bool)

# Arrays can be compared to single values using broadcasting:
>>> a = np.array([1, 3, 0], float)
>>> a > 2
array([False, True, False], dtype=bool)

# The any and all operators can be used to determine whether or not any or all elements of a
Boolean array are true:
>>> c = np.array([ True, False, False], bool)
>>> any(c)
True
>>> all(c)
False

# We can combine Boolean arrays with the standard Boolean operations
>>> ((a <= b) & (a == b)) == (a == b)
array([ True,  True,  True], dtype=bool)

>>> ((a <= b) | (a == b)) == (a <= b)
array([ True,  True,  True], dtype=bool)

# We can do the same thing with more weirdly named functions

>>> a = np.array([1, 3, 0], float)

>>> np.logical_and(a > 0, a < 3)
array([ True, False, False], dtype=bool)

>>> b = np.array([True, False, True], bool)
>>> np.logical_not(b)
array([False, True, False], dtype=bool)

>>> c = np.array([False, True, False], bool)
>>> np.logical_or(b, c)
array([ True, True, True], dtype=bool)

# The where function forms a new array from two arrays of equivalent size using a Boolean filter to choose between elements of the two. Its basic syntax is:
# where(boolarray, truearray, falsearray):
>>> a = np.array([1, 3, 0], float)
>>> np.where(a != 0, 1/a, a)
array([ 1.        ,  0.33333333,  0.        ])

# Broadcasting can also be used with the where function
>>> np.where(a > 0, 3, 2)

# The nonzero function gives a tuple of indices of the nonzero values in an array

>>> a = np.array([[0, 1, 0],[3, 2, 0]])
>>> a.nonzero()
(array([0, 1, 1]), array([1, 0, 1]))

# It is also possible to test whether the values are NaN or finite.
>>> a = np.array([1, np.nan, np.inf], float) # Can also use np.NaN, and np.Inf
>>> a
array([ 1., nan, inf])
>>> np.isnan(a)
array([False, True, False], dtype=bool)
>>> np.isfinite(a)
array([ True, False, False], dtype=bool)

# Unlike lists, arrays permit slicing using other arrays! Awesome!!!
>>> a = np.array([[6, 4], [5, 9]], float)
>>> a >= 6
array([[ True, False],
[False, True]], dtype=bool)
>>> a[a >= 6]
array([ 6., 9.])

# Equivalently
>>> c = a >= 6
>>> a[c]
array([ 6., 9.])

# More complicated selections can be achieved using Boolean expressions
>>> a[np.logical_and(a > 5, a < 9)]
array([ 6.])

>>> a[(a > 5) & (a < 9)]
array([ 6.])

# In addition to Boolean selection, it is possible to select using integer arrays. Here, the integer arrays contain the indices of the elements to be taken from an array. Consider the following one-dimensional example:
>>> a = np.array([2, 4, 6, 8], float)
>>> b = np.array([0, 0, 1, 3, 2, 1], int)
>>> a[b]
array([ 2., 2., 4., 8., 6., 4.])

# In other words, we take the 0th, 0th, 1st, 3rd, 2nd, and 1st elements of a, in that order, when we use b to select elements from a.

# Lists can also be used to achieve the same behavior as above:
>>> a = np.array([2, 4, 6, 8], float)
>>> a[[0, 0, 1, 3, 2, 1]]
array([ 2., 2., 4., 8., 6., 4.])

# For multidimensional arrays, we have to send multiple one-dimensional integer arrays to the selection bracket, one for each axis. An example:
>>> a = np.array([[1, 4], [9, 16]], float)
>>> x = np.array([0, 0, 1, 1, 0], int)      # The "x axis" indices
>>> y = np.array([0, 1, 1, 1, 1], int)      # The "y axis" indices
>>> a[x,y]
array([  1.,   4.,  16.,  16.,   4.])

# A special function take is also available to perform selection with integer arrays. This works in an identical manner as bracket selection:
>>> a = np.array([2, 4, 6, 8], float)
>>> b = np.array([0, 0, 1, 3, 2, 1], int)
>>> a.take(b)
array([ 2., 2., 4., 8., 6., 4.])
# So a.take(b) gives the exact same output as a[b] and a[[0, 0, 1, 3, 2, 1]]

# take also provides an axis argument, such that subsections of an multi-dimensional array can be taken across a given dimension.
>>> a = np.array([[0, 1], [2, 3]], float)
>>> b = np.array([0, 0, 1], int)
>>> a.take(b, axis=0)
array([[ 0., 1.],
       [ 0., 1.],
       [ 2., 3.]])
>>> a.take(b, axis=1)
array([[ 0.,  0.,  1.],
       [ 2.,  2.,  3.]])

# The opposite of the take function is the put function, which will take values from a source array and place them at specified indices in the array calling put.
>>> a = np.array(range(0,30), float)
>>> b = np.array([100, 101, 102], float)
>>> a.put([0, 3, 7], b)
array([ 100.,    1.,    2.,  101.,    4.,    5.,    6.,  102.,    8.,
          9.,   10.,   11.,   12.,   13.,   14.,   15.,   16.,   17.,
         18.,   19.,   20.,   21.,   22.,   23.,   24.,   25.,   26.,
         27.,   28.,   29.])

# The source array will be repeated if not the same size
>>> a = np.array(range(0,20), float)
>>> a.put([0,3,7,18], 999)
array([ 999.,    1.,    2.,  999.,    4.,    5.,    6.,  999.,    8.,
          9.,   10.,   11.,   12.,   13.,   14.,   15.,   16.,   17.,
        999.,   19.])

# Vector and Matrix mathematics!
>>> a = np.array([1, 2, 3], float)
>>> b = np.array([0, 1, 1], float)
>>> np.dot(a, b)
5.0

# The dot function can be used for standard matrix multiplication.
# The statement np.dot(b, a) is computing (1x2RowVector)*(2x2Matrix).
# The statement np.dot(a, c) is computing (2x2Matrix)*(2x2Matrix).
>>> a = np.array([[0, 1], [2, 3]], float)
>>> b = np.array([2, 3], float)
>>> c = np.array([[1, 1], [4, 0]], float)

>>> a
array([[ 0., 1.],
       [ 2., 3.]])

>>> np.dot(b, a)
array([ 6., 11.])

>>> np.dot(a, b)
array([ 3., 13.])

>>> np.dot(a, c)
array([[ 4., 0.],
       [ 14., 2.]])
       
>>> np.dot(c, a)
array([[ 2., 4.],
       [ 0., 4.]])

# It is also possible to generate inner, outer, and cross products of matrices and vectors. For vectors, note that the inner product is equivalent to the dot product:
>>> a = np.array([1, 4, 0], float)
>>> b = np.array([2, 2, 1], float)
>>> np.outer(a, b)
array([[ 2., 2., 1.],
       [ 8., 8., 4.],
       [ 0., 0., 0.]])

>>> np.inner(a, b)
10.0

>>> np.cross(a, b)
array([ 4., -1., -6.])

# The linalg submodule has routines for dealing with matrices and their inverses.
>>> a = np.array([[4, 2, 0], [9, 3, 7], [1, 2, 1]], float)
>>> a
array([[ 4., 2., 0.],
       [ 9., 3., 7.],
       [ 1., 2., 1.]])
>>> np.linalg.det(a)
-48.000000000000028

# We can also find the eigenvalues and eigenvectors of a matrix:
>>> vals, vecs = np.linalg.eig(a)

>>> vals
array([ 8.85591316,  1.9391628 , -2.79507597])

>>> vecs
array([[-0.3663565 , -0.54736745,  0.25928158],
       [-0.88949768,  0.5640176 , -0.88091903],
       [-0.27308752,  0.61828231,  0.39592263]])

# Inverting a matrix
>>> b = np.linalg.inv(a)
array([[ 0.22916667,  0.04166667, -0.29166667],
       [ 0.04166667, -0.08333333,  0.58333333],
       [-0.3125    ,  0.125     ,  0.125     ]])

>>> np.dot(a, b)
array([[  1.00000000e+00,   0.00000000e+00,  -2.22044605e-16],
       [  0.00000000e+00,   1.00000000e+00,   0.00000000e+00],
       [  0.00000000e+00,   0.00000000e+00,   1.00000000e+00]])

##############################
### Polynomial Mathematics ###
##############################

# NumPy supplies methods for working with polynomials. Given a set of roots, it is possible to show the polynomial coefficients:
>>> np.poly([-1, 1, 1, 10])
array([ 1, -11, 9, 11, -10])

# Here, the return array gives the coefficients corresponding to
# x^4 - 11*x^3 + 9*x^2 + 11*x - 10

# The opposite operation can be performed as well: given a set of coefficients, the root function returns all of the polynomial roots:
>>> np.roots([ 1, -11, 9, 11, -10])
array([ 10. +0.00000000e+00j,  -1. +0.00000000e+00j,   1. +9.63574370e-09j,
         1. -9.63574370e-09j])
         
>>> np.roots([1, 4, -2, 3])
array([-4.57974010+0.j, 0.28987005+0.75566815j, 0.28987005-0.75566815j])

# You can also integrate and differentiate polynomials!
>>> np.polyint([1, 1, 1, 1])
array([ 0.25      ,  0.33333333,  0.5       ,  1.        ,  0.        ])

>>> np.polyder([1./4., 1./3., 1./2., 1., 0.])
array([ 1.,  1.,  1.,  1.])

# The functions polyadd, polysub, polymul, and polydiv also handle proper addition, subtraction, multiplication, and division of polynomial coefficients, respectively.
>>> np.polymul([1,1,1],[1,1,1])
array([1, 2, 3, 2, 1])

# The function polyval evaluates a polynomial at a particular point. 
# Consider x^3 - 2*x^2 + 2 evaluated at = 4:
>>> np.polyval([1, -2, 0, 2], 4)
34

# Finally, the polyfit function can be used to fit a polynomial of specified order to a set of data using a least-squares approach. It returns a set of polynomial coefficients.
>>> x = [1,2,3,4,5,6,7,8]; y = [0,2,1,3,7,10,11,19];

# Linear regression
>>> np.polyfit(x,y,1)
array([ 2.48809524, -4.57142857])

# Quadratic regression (Fitting a quadratic function to the set of data points)
>>> np.polyfit(x,y,2)
array([ 0.375     , -0.88690476,  1.05357143])

# Simpler examples
>>> x = [0,5]; y = [5,0]; np.polyfit(x,y,1)
array([-1.,  5.])       # Line with slope -1

>>> x = [0,5]; y = [10,0]; np.polyfit(x,y,1)
array([-2., 10.])       # Line with slope -1/2

>>> x = [1,2,3]; y = map(lambda n: n**2, x); np.polyfit(x,y,2).round()
array([ 1., -0.,  0.])  # f(x) = x^2

##################
### Statistics ###
##################

# In addition to the mean, var, and std functions, NumPy supplies several other methods for returning statistical features of arrays.

# Median of an array
>>> a = np.array([1, 4, 3, 8, 9, 2, 3], float)
>>> np.median(a)
3.0

# Correlation matrix of two data vectors.
>>> a = np.array([[1, 2, 1, 3], [5, 3, 1, 8]], float)
>>> c = np.corrcoef(a)
>>> c
array([[ 1.        ,  0.72870505],
       [ 0.72870505,  1.        ]])

# Perfect correlation gives all ones, as expected
>>> a = np.array([[1, 2, 1, 3], [2, 4, 6, 8]], float)
>>> c = np.corrcoef(a)
>>> c
array([[ 1.,  1.],
       [ 1.,  1.]])

# We can do more than two data vectors
>>> a = np.array([[1, 2, 1, 3], [2, 4, 6, 8], [5, 3, 1, 8]], float)
>>> c = np.corrcoef(a)
>>> c
array([[ 1.        ,  0.67419986,  0.72870505],
       [ 0.67419986,  1.        ,  0.30263639],
       [ 0.72870505,  0.30263639,  1.        ]])

# If a subset of the vectors are perfectly correlated, we can easily tell:
>>> a = np.array([[1, 2, 3, 4], [2, 4, 6, 8], [5, 3, 1, 8]], float)
>>> c = np.corrcoef(a)
>>> c
array([[ 1.        ,  1.        ,  0.30263639],
       [ 1.        ,  1.        ,  0.30263639],
       [ 0.30263639,  0.30263639,  1.        ]])

# Similarly, the covariance for the data can be found
a = np.array([[1, 2, 3, 4], [5, 3, 1, 8]], float)
np.cov(a)
array([[ 1.66666667,  1.16666667],
       [ 1.16666667,  8.91666667]])

a = np.array([[1, 2, 3, 4], [2, 4, 6, 8], [5, 3, 1, 8]], float)
np.cov(a)
array([[ 1.66666667,  3.33333333,  1.16666667],
       [ 3.33333333,  6.66666667,  2.33333333],
       [ 1.16666667,  2.33333333,  8.91666667]])

###################################
### NumPy's submodule np.random ###
###################################

# Since "random" number generators are really pseudo-random, they generate their "randomness" using a so-called "seed" number.

# The random seed number can be set. It is always an integer.
np.random.seed(293423)

# Any program that starts with the same seed will generate exactly the same sequence of random numbers each time it is run. This can be useful for debugging purposes, but one does not need to specify the seed and in fact, when we perform multiple runs of the same simulation to be averaged together, we want each such trial to have a different sequence of random numbers.If this command is not run, NumPy automatically selects a random seed (based on the time) that is different every time a program is run.

# An array of random numbers in the half-open interval [0.0, 1.0) can be generated:
>>> np.random.rand(5)
array([ 0.33677247,  0.52693437,  0.79529578,  0.78867702,  0.02147624])

# The rand function can be used to generate two-dimensional random arrays, or the resize function could be employed here:
>>> np.random.rand(2,3)
array([[ 0.50431753, 0.48272463, 0.45811345],
       [ 0.18209476, 0.48631022, 0.49590404]])
       
>>> np.random.rand(6).reshape((2,3))
array([[ 0.72915152, 0.59423848, 0.25644881],
       [ 0.75965311, 0.52151819, 0.60084796]])

# To generate a single random number in [0.0, 1.0),

>>> np.random.random()
0.07049390040490355

# To generate random integers in the range [min, max) use randint(min, max):
>>> np.random.randint(5, 10)
9

# In each of these examples, we drew random numbers form a uniform distribution. NumPy also includes generators for many other distributions, including the Beta, binomial, chi-square, Dirichlet, exponential, F, Gamma, geometric, Gumbel, hypergeometric, Laplace, logistic, log-normal, logarithmic, multinomial, multivariate, negative binomial, noncentral chi-square, noncentral F, normal, Pareto, Poisson, power, Rayleigh, Cauchy, student's t, triangular, von Mises, Wald, Weibull, and Zipf distributions.

# To draw from the discrete Poisson distribution with lambda = 6.0,
>>> np.random.poisson(6.0)
5

# To draw from this distribution 10 times
>>> np.random.poisson(6.0, 10)
array([4, 8, 8, 3, 6, 3, 8, 9, 6, 5])

# To draw from a continuous normal (Gaussian) distribution with 
# mean = 1.5 and stdev = 4.0
>>> np.random.normal(1.5, 4.0)
7.648297724944445

# To check and make sure the mean is really 1.5, and the stdev is really 4, etc.
>>> N=1000000

>>> np.mean(np.random.normal(1.5, 4.0, N))
1.5015498635266455

>>> np.std(np.random.normal(1.5, 4.0, N))
3.9932275453671822

>>> np.var(np.random.normal(1.5, 4.0, N))
16.02152047915239

>>> np.median(np.random.normal(1.5, 4.0, N))
1.5008489733426145

# To draw from a standard normal distribution (mean=0,std=1), omit the arguments:
>>> np.random.normal()
0.674663300597176

# To draw multiple values, use the optional size argument:
>>> np.random.normal(size=5)
array([ 0.12146235,  0.13476059, -1.20704321, -1.01170911,  0.0854047 ])

# The random module can also be used to randomly shuffle the order of items in a list. This is sometimes useful if we want to sort a list in random order:
>>> v = range(10)
[0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
>>> np.random.shuffle(v)
[8, 2, 5, 4, 9, 1, 0, 6, 3, 7]

# Notice that the shuffle function modifies the list in place, meaning it does not return a new list but rather modifies the original list itself.

# That's it for now!
# NumPy can do a buttload more stuff.
# For more details, see the NumPy documentation at:
# http://docs.scipy.org/doc/

# And check out SciPy too!
# Holy shit! This is awesome!
