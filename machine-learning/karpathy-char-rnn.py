#!/usr/bin/python3

"""
Adapted from code by the great Andrej Karpathy (@karpathy)
Anything brilliant in what follows is his.
"""

import os
import sys
import numpy as np


if len(sys.argv) == 1:
    print("usage: {0} <text-file>".format(os.path.basename(sys.argv[0])))
    sys.exit(1)

input_txt = sys.argv[1]

# input is a plain text file
data = open(input_txt, 'r').read()
print("Determining vocabulary.")
chars = list(set(data))
data_size, vocab_size = len(data), len(chars)
char_to_ix = { ch:i for i,ch in enumerate(chars) }
ix_to_char = { i:ch for i,ch in enumerate(chars) }
print("Input file has %d characters (%d unique)." % (data_size, vocab_size))

# hyperparameters
hidden_size = 100     # size of the hidden layer
seq_length = 25       # number of steps to unroll the RNN for
learning_rate = 1e-1  # tweak this to get more creative or more conservative networks

# model parameters
init_scale = 0.01 # amount to shrink the samples we take from the standard normal distribution below
Wxh = np.random.randn(hidden_size, vocab_size) *init_scale # input layer to hidden layer
Whh = np.random.randn(hidden_size, hidden_size)*init_scale # hidden layer to hidden layer
Why = np.random.randn(vocab_size, hidden_size) *init_scale # hidden layer to output layer

bh = np.zeros((hidden_size, 1)) # hidden layer bias vector

# The "outputs" are single letters in the vocabulary
# or rather, inferences as to the most probably next letter.
# We'll use those inferences to generate text character by character.
by = np.zeros((vocab_size, 1))  # output layer bias vector

def loss_function(inputs, targets, hidden_layer_initial_state):

    """
    inputs and targets are both lists of integers.
    hidden_layer_initial_state is Hx1 array of initial hidden state
    returns the loss, gradients on model parameters, and last hidden state
    """
    xs, hs, ys, ps = {}, {}, {}, {}
    hs[-1] = np.copy(hidden_layer_initial_state)
    loss = 0

    # forward pass
    for t in range(len(inputs)):
        xs[t] = np.zeros((vocab_size,1)) # encode in 1-of-k representation
        xs[t][inputs[t]] = 1
        hs[t] = np.tanh(np.dot(Wxh, xs[t]) + np.dot(Whh, hs[t-1]) + bh) # hidden state
        ys[t] = np.dot(Why, hs[t]) + by # unnormalized log probabilities for next chars
        ps[t] = np.exp(ys[t]) / np.sum(np.exp(ys[t])) # probabilities for next chars
        loss += -np.log(ps[t][targets[t],0]) # softmax (cross-entropy loss)

    # backward pass: compute gradients going backwards
    dWxh, dWhh, dWhy = np.zeros_like(Wxh), np.zeros_like(Whh), np.zeros_like(Why)
    dbh, dby = np.zeros_like(bh), np.zeros_like(by)
    dhnext = np.zeros_like(hs[0])

    for t in reversed(range(len(inputs))):

        dy = np.copy(ps[t])

        # backprop into y.
        # see http://cs231n.github.io/neural-networks-case-study/#grad if confused here
        dy[targets[t]] -= 1

        dWhy += np.dot(dy, hs[t].T)
        dby += dy
        dh = np.dot(Why.T, dy) + dhnext  # backprop into h
        dhraw = (1 - hs[t] * hs[t]) * dh # backprop through tanh nonlinearity
        dbh += dhraw
        dWxh += np.dot(dhraw, xs[t].T)
        dWhh += np.dot(dhraw, hs[t-1].T)
        dhnext = np.dot(Whh.T, dhraw)

    for dparam in [dWxh, dWhh, dWhy, dbh, dby]:
        np.clip(dparam, -5, 5, out = dparam) # clip to mitigate exploding gradients

    return loss, dWxh, dWhh, dWhy, dbh, dby, hs[len(inputs)-1]


def sample(h, seed_ix, n):
    """ 
    sample a sequence of integers from the model 
    h is memory state, seed_ix is seed letter for first time step
    """
    x = np.zeros((vocab_size, 1))
    x[seed_ix] = 1
    ixes = []
    for t in range(n):
        h = np.tanh(np.dot(Wxh, x) + np.dot(Whh, h) + bh)
        y = np.dot(Why, h) + by
        p = np.exp(y) / np.sum(np.exp(y))
        ix = np.random.choice(range(vocab_size), p=p.ravel())
        x = np.zeros((vocab_size, 1))
        x[ix] = 1
        ixes.append(ix)
    return ixes


n, p = 0, 0
mWxh, mWhh, mWhy = np.zeros_like(Wxh), np.zeros_like(Whh), np.zeros_like(Why)
mbh, mby = np.zeros_like(bh), np.zeros_like(by)     # memory variables for adagrad
smooth_loss = -np.log(1.0/vocab_size)*seq_length    # loss at iteration 0
while True:
    # prepare inputs (we're sweeping from left to right in steps seq_length long)
    if p+seq_length+1 >= len(data) or n == 0: 
        hidden_layer_initial_state = np.zeros((hidden_size,1)) # reset RNN memory
        p = 0 # go from start of data

    # turn each character into its numerical index
    inputs = [char_to_ix[ch] for ch in data[p:p+seq_length]]
    targets = [char_to_ix[ch] for ch in data[p+1:p+seq_length+1]]

    # sample from the model now and then
    if n % 100 == 0:
        sample_ix = sample(hidden_layer_initial_state, inputs[0], 200)
        txt = ''.join(ix_to_char[ix] for ix in sample_ix)
        print('----\n {0} \n----'.format(txt))

    # forward seq_length characters through the net and fetch gradient
    loss, dWxh, dWhh, dWhy, dbh, dby, hidden_layer_initial_state = \
        loss_function(inputs, targets, hidden_layer_initial_state)

    smooth_loss = smooth_loss * 0.999 + loss * 0.001

    if n % 100 == 0:
        print('iter %d, loss: %f' % (n, smooth_loss)) # print progress
  
    # perform parameter update with adagrad
    for param, dparam, mem in zip([Wxh, Whh, Why, bh, by], 
                                  [dWxh, dWhh, dWhy, dbh, dby], 
                                  [mWxh, mWhh, mWhy, mbh, mby]):
        mem += dparam * dparam
        param += -learning_rate * dparam / np.sqrt(mem + 1e-8) # adagrad update

    p += seq_length # move data pointer
    n += 1          # iteration counter 
