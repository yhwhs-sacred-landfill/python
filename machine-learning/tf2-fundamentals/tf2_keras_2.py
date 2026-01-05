#!/usr/bin/env python3

import pickle
import functools
import numpy as np
import pandas as pd
import tensorflow as tf
import tensorflow.keras as keras
import tensorflow.keras.layers as layers

def to_float(df):
    for col in df.columns:
        df[col] = df[col].astype(float)
        df[col] = (df[col] - df[col].mean()) / df[col].std()
    return df

def train_test_split(df, subjects, predicted_column):

    df_train = df.drop(subjects, axis = 0)
    df_test = df.loc[subjects]

    y_train = pd.DataFrame(df_train.pop(predicted_column))
    x_train = df_train

    y_test = pd.DataFrame(df_test.pop(predicted_column))
    x_test = df_test

    return (x_train, y_train), (x_test, y_test)

df = to_float(pickle.load(open('eu.pkl', 'rb')))
subjects = ['is-ch']
predicted_column = 'num_an'

(x_train, y_train), (x_test, y_test) \
    = train_test_split(df, subjects, predicted_column)


leaky_relu = functools.partial(keras.activations.relu, alpha = 0.2)

input_dim = len(x_train.columns)

model = keras.models.Sequential([
    layers.Dense(input_dim, activation = leaky_relu),
    layers.Dense(32, activation = leaky_relu),
    layers.Dropout(0.5),
    layers.Dense(32, activation = leaky_relu),
    layers.Dropout(0.5),
    layers.Dense(1),
])

model.compile(
    optimizer = 'adam',
    loss = 'mse',
    metrics = ['mse'],
)

model.fit(x = x_train.values, y = y_train.values, epochs = 100)

y_pred = pd.DataFrame(
    model.predict(x_test.values).reshape(-1),
    index = y_test.index,
    columns = [f'{predicted_column}_pred']
)

df_pred = pd.concat(
    [y_pred, y_test],
    axis = 1,
)

print(df_pred)
