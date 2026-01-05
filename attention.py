#!/usr/bin/env python3

__all__ = [
    'softdict',
]

class softdict(dict):

    """
        Dictionary with attention indexing.

        The signature of attention is:
        {k:v} -> (k -> k -> Num) -> k -> v

        This class takes the first two in __init__,
        and the final argument in __call__.

        It also supports __getitem__ for getting the
        original dictionary data.
    """

    def __init__(self, dictionary, similarity):
        super().__init__(dictionary)
        self.similarity = similarity

    def normalize(self, scalars):
        norm = sum(scalars)
        return [s/norm for s in scalars]

    def attn(self, q):
        return self.normalize([self.similarity(q, k) for k in self.keys()])

    def __call__(self, q):
        attn = self.attn(q)
        return sum([w*v for w, v in zip(attn, self.values())])



from tensorflow.keras.layers import Layer

class Attention(Layer):

    """
        Fundamental Theora of the Napkin
        ================================
        1. Differentiable __getitem__ for lists is:
           hard: list[n]  -->  <onehot(argmax(k))|list>
           soft: list[n]  -->  <softmax(k)|list>

        2. Differentiable __getitem__ for dicts is:
           let qkT = [similarity(k,q) := <k|q> for k,v in dict.items()]
           hard: dict[q]  -->  <onehot(argmax(qkT))|dict.values()>
           soft: dict[q]  -->  <softmax(qkT)|dict.values()>


        Against that background:

        Attention is a soft dictionary in which:
        1. __getitem__ is vectorized, and
        2. the keys passed to __getitem__ need not be exact elements of the dict.

        For any common shape vector s:
        Q: (*s, q, k) = (*s, num_getitems_calls, length_of_keys)
        K: (*s, n, k) = (*s, length_of_dict, length_of_keys)
        V: (*s, n, v) = (*s, length_of_dict, length_of_vals)

        Output should therefore be something of shape:
        A: (*s, q, v)

        By dimensional analysis, there
        are two natural contractions we
        can start with:
        1. Q @ K.T
        2. K @ V

        We proceed as follows:
        KT  is of shape (*s, k, n)
        QKT is of shape (*s, q, n)
        Attn := softmax(QKT, -1) is still (*s, q, n)
        Attn @ V is of shape (*s, q, v)

        where q is the number of queries (soft __getitem__ calls)
        and n is the length of our dict.

        Interpretation
        ==============
        1. We have a dictionary with n keys and values.
        2. The keys are k dimensional vectors.
        3. The values are v dimensional vectors.
        4. We call __getitem__ on this dictionary q times.
        5. The output shape is therefore (*s, q, v)


        General Attention
        =================
        Q: (*s, q, k)
        K: (*s, n, k)
        V: (*s, n, v)
        O: (*s, q, v)


        Self Attention
        ==============
        The special case in which q == k (i.e., Q.shape[-1] == K.shape[-1]).

        Q: (*s, n, k)
        K: (*s, n, k)
        V: (*s, n, v)
        O: (*s, n, v)

        Imagine for every ticker we have some features.
        We want to let each ticker look at other tickers.
        * e.g., Each ticker is asked "Which of these tickers maximizes func(you, them)?"

        Ways to Make Attention Learnable
        ================================

        1. Learn a dictionary (i.e., learn K and V, given their dimensions)
        2. Learn to index into an existing dictionary (i.e., learn Q(features), given K and V)

    """

    def __init__(self):
        super().__init__()

    def call(self, Q, K, V):
        QKT = tf.matmul(Q, K, transpose_b=True)
        Attn = softmax(QKT, axis=-1)
        return tf.matmul(Attn, V)


def example():
    import string
    import editdistance
    words = ['apple', 'banana', 'bat', 'fat', 'hat', 'mat', 'sat', 'fat', 'xylophone']
    dictionary = {k: np.array([k.count(a) for a in string.ascii_lowercase]) for k in words}

    d = {
        'a_count':  lambda word: word.count(a),
        'length':   lambda word: len(word),
        'n_vowels': lambda word: sum([word.count(a) for a in 'aeiou']),
    }

    # example 1
    sd = SoftDict(dictionary, lambda a, b: 1 if editdistance.eval(a,b) == 1 else 0)
    value = sd('cat')
    output1 = {k:v for k,v in zip(string.ascii_lowercase, value)}
    output1

    # example 2
    sd = SoftDict(dictionary, lambda a, b: len(set(a) & set(b)))
    value = sd('cat')
    output2 = {k:v for k,v in zip(string.ascii_lowercase, value)}
    output2

    # example of softdict
    similarity = lambda a, b: 1 if editdistance.eval(a,b) == 1 else 0

    d = softdict(dictionary, lambda a, b: np.exp(-editdistance.eval(a, b)))
    value = d('cat')
    o = {k:v for k,v in zip(string.ascii_lowercase, value)}
    o

