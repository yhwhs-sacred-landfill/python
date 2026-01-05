#!/usr/bin/env python3

import numpy as np
import tensorflow as tf
from tensorflow.keras import layers, models, activations
from tensorflow.keras.layers import Layer, Input, Dense
from tensorflow.keras.layers import GRUCell, GRU, LSTMCell, LSTM, RNN
from tensorflow.keras.layers import Embedding
from tensorflow.keras.layers import TextVectorization
from tensorflow.keras.models import Model, Sequential
from tensorflow.keras.activations import relu, softmax


features = alpha.features.example_features()
tickers = get_s_and_p_500()[:25]
m = features.load(tickers)
t = m.to_metatensor()
t.index
M = t.to_multiframe()
(m == M).all(axis=None)

data = features.load(tickers)

def make_rnn(dims, activation='relu', **rnn):
    funcs = [activation]*(len(dims)-1) + [None]
    cells = [GRUCell(dim, func) for dim, func in zip(dims, funcs)]
    return RNN(cells, **rnn)

rnn = make_rnn(dims=[16, 8, 4], return_sequences=True)

dataset = data.iter().shuffle(1024).batch(100).map(pd.concat)

for batch in dataset:
    t = batch.to_metatensor()
    o = rnn(t)
    break

columns = [f"feelings_{n}" for n in range(o.shape[-1])]
m = MultiFrame.from_ragged(o, index=t.index, columns=columns)

