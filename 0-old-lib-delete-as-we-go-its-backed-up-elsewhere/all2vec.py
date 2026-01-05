#!/usr/bin/env python3

"""
    all2vec
    =======

    Never. Discard. Data.

    * Dates are features.
    * Ticker names are features.
    * All those floats we compute from prices
      that don't work are features.

    Each cell of our data is a sentence of the form:

    On [date], [ticker]'s [feature] was [value]     i.e.,

    At [Time], [Noun]'s [Adjective] was [Scalar]

    Our models currently only see the values of [Scalar].
    They expect a vector [Adjective]s with a hard-coded length and order.
    And we have no way to ask them what they "think" post-training.

    A trained model is a reflex, and we're left to run it and wonder.

    Suppose instead, for any task and loss function, the following
    were all learned as a side effect of training:

    1. If two tickers are similar for many features, they're similar.
    2. If two tickers are similar at many times, they're similar.
    3. If two features are similar for many tickers, they're similar.
    4. If two features are similar for many times, they're similar.
    5. If two times are similar for many tickers, they're similar.
    6. If two times are similar for many features, they're similar.

    Any trained model of this form can be queried in transparent ways:

    * What is the most similar date to D, among all past dates?
    * What is the most similar ticker to T, among all tickers in [list]?
    * What was the most similar feature to F during the 2008 crash?

"""

import tensorflow as tf
from tensorflow.keras.activations import softmax
from functools import lru_cache

THOUGHT_DIM = 1024

def dot(a, b):
    return tf.reduce_sum(a*b)

def norm(a):
    return tf.sqrt(dot(a, a))

def stack_values(d):
    return tf.stack(list(d.values()), axis=0)

def new_thought():
    return tf.Variable(tf.random.normal(shape=[THOUGHT_DIM]))


class Noun:

    instances = {}

    def __new__(cls, name):
        if name in cls.instances:
            return cls.instances[name]
        self = object.__new__(cls)
        self.name = name
        self.t = new_thought()
        return self

    def thought(self):
        return self.t

    def question(self, t):
        # given a thought, how can we get a thought-preimage for nouns?
        # nouns are like singleton categorical variables.
        # so we need an associative memory (i.e., instances dict)
        #
        # something like the "top k most similar nouns"
        # is probably what we want here.
        #
        # note how similar this is to attention.
        # (i.e., it's attention minus the lossy final step)
        sims = {ni:dot(ti,t) for ni,ti in self.instances.items()}
        keys = list(sims.keys())
        dots = list(sims.values())
        weights = softmax(dots)
        return dict(zip(keys, weights))


class Adjective:
    def __init__(self, name):
        self.name = name
        self.w = new_thought()
        self.b = new_thought()

    def __repr__(self):
        return repr({'w': self.w, 'b': self.b})

    def sense(self, x):
        return x

    def thought(self, x):
        s = self.sense(x)
        return self.w*s + self.b

    def question(self, t):
        return tf.reduce_mean((t - self.b)/self.w)


class Date:

    def __init__(self, name):
        self.name = name
        self.y = new_thought()
        self.m = new_thought()
        self.d = new_thought()

    def sense(self, date):
        y = (date.year-1970)/50
        m = date.month/12
        d = date.day/31
        return (y, m, d)

    def thought(self, date):
        y, m, d = self.sense(date)
        return self.y*y + self.m*m + self.d*d

    def question(self, t):
        # TODO: given a thought, make a linear best-guess
        # of the date it corresponds to. If you see a cowboy
        # hat, think 1800s. If you see a powdered wig, think
        # 1700s. It's 100% ok if this map isn't well-defined.
        # The model should do its best. (e.g., "This smells like 2008")
        raise NotImplementedError


from alpha import Features, Drawdown, PercentChange, Price
from alpha import RollSharpe, RollAlpha, RollBeta
windows = [2**n for n in range(1, 8)]
windows = [4,8]
FEATURES = Features(
      [Drawdown(w) for w in windows] \
    + [RollSharpe(w) for w in windows] \
    + [RollAlpha(w, 'SPY') for w in windows] \
    + [RollBeta(w, 'SPY') for w in windows]
)

tickers = ['NVDA', 'MU', 'TLT', 'TMF', 'GLD', 'SLV']
data = FEATURES.load(tickers)

# Learnables
NOUNS = {name: Noun(name) for name in tickers}
ADJECTIVES = {(name := str(f)): Adjective(name) for f in FEATURES}

# this date is "about" the scalar values in data,
# but we could have other named date instances,
# e.g., when the company was founded,
# the last time it did a stock split, etc.
dates = ['now']
DATES = {name: Date(name) for name in dates}


nows = data.index.get_level_values(0)

# training loop starts here
now = random.choice(nows)

# xp is an experience
xp = data.xs(now)
xp_nouns      = xp.index.tolist()
xp_adjectives = xp.columns.tolist()
xp_dates      = now

date_thoughts = {now: date.thought(now) for name, date in DATES.items()}
noun_thoughts = {name: noun.thought() for name, noun in NOUNS.items()}
adje_thoughts = {name: adje.b for name, adje in ADJECTIVES.items()}

prop_thoughts = {}
for aname, adjective in ADJECTIVES.items():
    avals = xp[aname]
    for nname, aval in dict(avals).items():
        n_thought = NOUNS[nname].thought()
        a_thought = adjective.thought(aval)
        prop_thought = n_thought + a_thought # free function
        prop_thoughts[(nname, aname, aval)] = prop_thought
        print(f"{nname} has {aname} of {aval}")

date_thoughts_tensor = stack_values(date_thoughts)
noun_thoughts_tensor = stack_values(noun_thoughts)
adje_thoughts_tensor = stack_values(adje_thoughts)
prop_thoughts_tensor = stack_values(prop_thoughts)

thoughts = tf.concat([
    date_thoughts_tensor,
    noun_thoughts_tensor,
    prop_thoughts_tensor,
], axis=0)

thought = tf.reduce_sum(thoughts, axis=0)

date_thoughts
noun_thoughts
adje_thoughts
prop_thoughts

### TODO: Monday
### At this point we should be able to do unsupervised
### learning on the data using the .question() methods
### on each data type.

