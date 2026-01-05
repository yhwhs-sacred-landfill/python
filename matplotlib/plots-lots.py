#!/usr/bin/env python

import os, sys
import random
import numpy as np
import matplotlib
import matplotlib.pyplot as plt

rotate   = lambda pairs: list(zip(*pairs))
rangelen = lambda obj: list(range(len(obj)))
coin     = lambda p = 0.5: np.random.binomial(1, p)
dice     = lambda n = 9: random.randint(0, n)


N = 12 # the number of bins
x1 = np.random.normal(6, 2, 1000)
x2 = np.random.binomial(10, 0.5, 1000)
x3 = np.random.uniform(0, 10, 1000)
x4 = np.random.normal(6, 2, 1000) ** 2

plt.figure(1)

### NOTE: In the plt.subplot call, the arguments are:
### plt.subplot(total_rows, total_cols, index)
### That is, in a grid "total_rows" high by "total_cols" wide,
### place this plot at the "index" location, counting in reading order.

#--- top left ---
plt.subplot(2, 2, 1) 
n1, bins1, patches1 = plt.hist(
    x1, N, facecolor="g", range=[1, N], normed = True
)
# plt.xlabel('Bins' )
plt.ylabel('Frequency')
plt.title("Gaussian samples")

#--- top right ---
plt.subplot(2, 2, 2)
n       = 200
ys      = np.random.rand(n)
zs      = ys + np.random.rand(n)/2
xs      = np.arange(n)
plt.fill_between(xs, 0,  ys, color='m')
plt.fill_between(xs, ys, zs, color='y')
plt.ylabel('Intensity')
plt.title("Random waffles")

#--- bottom left ---
plt.subplot(2, 2, 3)
randoms = lambda n = 100: np.random.rand(n)
plt.plot(randoms(99), randoms(99), 'o', color='#dd8888')
plt.plot(randoms(10), randoms(10), 'o', color='#22dd22')
plt.title( "A bunch of dots")
plt.xlabel('Random')
plt.ylabel('Random')

#--- bottom right ---
plt.subplot(2, 2, 4)
t = np.arange(0, 3, 0.2)
plt.plot(
    t,  t**2,               'r^--', # red   + triangle + dashed-lines
    t,  2*(t**2),           'bs-',  # blue  + squares  + solid-lines
    t,  5*(1+np.sin(2*t)),  'go:'   # green + circles  + dotted-lines
)
plt.title("Pussy per unit time")
plt.xlabel('Time')
plt.ylabel('Pussy')
plt.xticks(t, [1960]+['']*(len(t)-2)+[2015])
plt.legend(['Kenny G', 'Your mom', 'Buzz Aldrin'])

plt.show()


sys.exit(0)


##################
### HISTOGRAMS ###
##################

# the number of bins
N = 12  

# the samples
samples = np.array([1, 1, 1, 3, 2, 5, 1, 10, 10, 8])

n, bins, patches = plt.hist(samples, N, facecolor = "magenta",
                            range = [1, N], normed = True)
plt.xlabel('bins')
plt.ylabel('Probability')
plt.show()

#############################
### HISTOGRAMS LIKE CRAZY ###
#############################
samples1 = [1, 1, 1, 3, 2, 5, 1, 10, 10, 8]
samples2 = [6, 6, 6, 1, 2, 3, 9, 12 ] 
samples3 = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 10, 11, 12]

N = 12 # number of bins
hist1 = np.array([0] * N )
hist2 = np.array([0] * N )
hist3 = np.array([0] * N )

# create two histograms. Values of 1 go in Bin 0
for x in samples1:
    hist1[x-1] += 1
for x in samples2:
    hist2[x-1] += 1
for x in samples3:
    hist3[x-1] += 1

# display the bar-graph
width = 1
p1 = plt.bar( np.arange(0,N)+0.5, hist1, width, 
        color='#9932cc' )
p2 = plt.bar( np.arange(0,N)+0.5, hist2, width, 
        color='#ffa500', bottom=hist1 )
p3 = plt.bar( np.arange(0,N)+0.5, hist3, width, 
        color='#d2691e', bottom=hist1+hist2 )
plt.legend( (p1[0], p2[0], p3[0]), ( 'hist1', 'hist2', 'hist3' ) )
plt.xlabel( 'Bins' )
plt.ylabel( 'Count' )
#plt.axis([1, 46, 0, 6])
plt.xticks( np.arange( 1,N+1 ) )
plt.axis( [width/2.0, N+width/2.0, 0, max( hist1+hist2+hist3)] )
plt.show()

##################
### BAR GRAPHS ###
##################
N  = 10
xs = np.arange(0,10)
ys = [dice(100) for i in range(N)]
plt.bar(xs, ys, width = 2/3, color="g")
plt.ylabel('Goodness')
plt.show()

####################
### FILL BETWEEN ###
####################
N       = 200
ys      = uniforms(N)
zs      = ys + uniforms(N)/2
xs      = np.arange(N)
labels  = ["data(%s)" % k for k in range(N)]
samples = [labels[i] if (i % int(N/4) == 0) else '' for i in range(N)]
plt.fill_between(xs, 0,  ys, color='m')
plt.fill_between(xs, ys, zs, color='y')
# plt.axis([0, N, 0, max(zs)])
plt.axis(xmin = 0, xmax = N, ymin = 0, ymax = max(zs))
dx = xs[1] - xs[0]
plt.xticks(xs + dx/2, samples)
plt.show()

##########################
### CALLING CONVENTION ###
##########################
# Fucking god this API is goofy.

### SUBPLOT OBJECTS ###
fig, ax = plt.subplots()
ax.plot(randoms(), randoms(), 'o')
x = np.arange(0, 10, 0.1);
y = np.sin(x)
plt.plot(x, y)
plt.show()

### POSITIONAL ARGUMENTS ###
plt.plot([1,3,2,4])         # omitting xs gives us integer spacing
plt.show()                  # This is a *weird* calling convention

x = [1, 2, 3, 4, 5, 6]
y = [1, 2, 4, 3, 6, 5]  
plt.plot(x, y, ':rs')       # ':' gives dashed lines, 's' gives squares
plt.axis([0,10,0,6])        # axis.__call__ sets [xmin,xmax,ymin,ymax]
plt.show()

randoms = lambda: np.random.rand(100)
xs = randoms()
ys = randoms()
fig, ax = plt.subplots()
ax.plot(xs, ys, 'o')
plt.show()

t = np.arange(1, 5, 0.1)
plt.plot(
    t,  t**2,       'r^--',     # red   + triangle + dashed-lines
    t,  3*(t**2),   'bs-',      # blue  + squares  + solid-lines
    t,  (t**3),     'go:'       # green + circles  + dotted-lines
)
plt.show()

data = [(1,0), (2,0.1), (3,1.1), (4,1.2), (5,2.3), (6,3.5), (7,5.8)]
plt.plot(*zip(*data))
plt.show()

from jlib import rotate
data = [(1,0), (2,0.1), (3,1.1), (4,1.2), (5,2.3), (6,3.5), (7,5.8)]
plt.plot(*rotate(data))
plt.show()



