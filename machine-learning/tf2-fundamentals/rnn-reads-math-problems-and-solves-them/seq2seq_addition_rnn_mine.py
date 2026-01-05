#!/usr/bin/env python3

import sys
import random
import numpy as np
import tensorflow as tf

from tensorflow.keras.layers import Input, Dense
from tensorflow.keras.layers import LSTM, LSTMCell, GRU, GRUCell
from tensorflow.keras.layers import RepeatVector, TimeDistributed
from tensorflow.keras.models import Sequential, Model

from sklearn.model_selection import train_test_split

from jlib import colors


class OneHotRepresentation:

    def __init__(self, chars):
        self.chars = sorted(set(chars))
        self.char_indices = dict((c, i) for i, c in enumerate(self.chars))
        self.indices_char = dict((i, c) for i, c in enumerate(self.chars))

    def encode(self, input_str, num_rows):
        x = np.zeros((num_rows, len(self.chars)))
        for i, c in enumerate(input_str):
            x[i, self.char_indices[c]] = 1
        return x

    def decode(self, tensor, calc_argmax=True):
        if calc_argmax:
            tensor = tensor.argmax(axis=-1)
        return ''.join(self.indices_char[x] for x in tensor)


def generate_questions(ops_dict,
                       training_size,
                       max_question_length, 
                       max_digits_per_number,
                       reverse_questions):

    questions = []
    answers = []
    seen = set()
    print('Generating data...')

    max_answer_length = max_digits_per_number + 1

    min_int = 0
    max_int = (10**max_digits_per_number)-1 # 3 -> 10**3 -1 == 1000 - 1 = 999
    #get_random_int = lambda: np.random.randint(min_int, max_int)

    def get_random_int():
        num_digits = np.random.randint(1, 3)
        digit_chars = '令億兒散死無流起巴酒石'
        encoded_digit_strs = [random.choice(digit_chars) for _ in range(num_digits)]
        #decoded_digit_list = representation.encode(encoded_digit_list, len(encoded_digit_strs))
        char_to_indices = dict((c, i) for i, c in enumerate(digit_chars))
        actual_number_string_list = [char_to_indices[c] for c in encoded_digit_strs]
        actual_number_string = ''.join(map(str, actual_number_string_list))
        actual_number = int(actual_number_string)
        encoded_number_str = ''.join(encoded_digit_strs)
        return encoded_number_str, actual_number

    ops_dict_items = list(ops_dict.items())

    while len(questions) < training_size:

        a_str, a = get_random_int()
        b_str, b = get_random_int()
        op_name, op = random.choice(ops_dict_items)

        # Skip any addition questions we've already seen
        # Also skip any such that x+Y == Y+x (hence the sorting).

        ordered_values = sorted([a, b])
        key = tuple((*ordered_values, op_name))

        if key in seen:
            continue

        seen.add(key)

        #if op_name == '-':
        #    a, b = max([a, b]), min([a, b])

        # Pad the data with spaces such that it is always MAX_QUESTION_LENGTH.
        question = f"{a_str}{op_name}{b_str}"
        question = f"{question:<{max_question_length}}"

        # Answers can be of maximum size MAX_ANSWER_LENGTH.
        answer = f"{op(a,b)}"
        answer = f"{answer:<{max_answer_length}}"

        if reverse_questions:
            # Reverse the query, e.g., '12+345  ' becomes '  543+21'. (Note the
            # space used for padding.)
            question = question[::-1]

        questions.append(question)
        answers.append(answer)

    print(f'Total addition questions: {len(questions)}')

    return (questions, answers)


def vectorize_questions(questions, answers):

    print('Vectorizing questions and answers')

    # (batch_size, timesteps, features)
    x_shape = (len(questions), MAX_QUESTION_LENGTH, NUM_CHARS)

    # (batch_size, output_slots, features)
    y_shape = (len(questions), MAX_ANSWER_LENGTH, NUM_CHARS)

    x = np.zeros(x_shape, dtype=np.bool)
    y = np.zeros(y_shape, dtype=np.bool)

    for n, (question, answer) in enumerate(zip(questions, answers)):
        x[n] = representation.encode(question, MAX_QUESTION_LENGTH)
        y[n] = representation.encode(answer, MAX_ANSWER_LENGTH)

    # the question ' 33+282' is encoded as:
    # 
    # [[1., 0., 0., 0., 0., 0., 0., 0., 0., 0., 0., 0.],   |   ' '
    #  [0., 0., 0., 0., 0., 1., 0., 0., 0., 0., 0., 0.],   |   '3'
    #  [0., 0., 0., 0., 0., 1., 0., 0., 0., 0., 0., 0.],   |   '3'
    #  [0., 1., 0., 0., 0., 0., 0., 0., 0., 0., 0., 0.],   |   '+'
    #  [0., 0., 0., 0., 1., 0., 0., 0., 0., 0., 0., 0.],   |   '2'
    #  [0., 0., 0., 0., 0., 0., 0., 0., 0., 0., 1., 0.],   |   '8'
    #  [0., 0., 0., 0., 1., 0., 0., 0., 0., 0., 0., 0.]]   |   '2'
    # 
    #  ' '  +   0   1   2   3   4   5   6   7   8   9
    #   ^ one hot slots

    # Shuffle (x, y) in unison as the later parts of x
    # will almost all be larger digits.

    assert x.shape[0] == y.shape[0]
    indices = np.arange(x.shape[0])
    permutation = np.random.permutation(indices)

    x = x[permutation]
    y = y[permutation]

    return (x, y)


def build_model_seq(batch_size, hidden_size = 128, num_decoder_layers = 1):

    # Try replacing GRU, or SimpleRNN.
    RNN = LSTM

    print('Building model...')

    model = Sequential()

    # "Encode" the input sequence using an RNN, producing an output of 
    # HIDDEN_SIZE. Note: In a situation where your input sequences have a
    # variable length, use input_shape=(None, num_feature).

    model.add(
        RNN(hidden_size, input_shape=(MAX_QUESTION_LENGTH, NUM_CHARS))
    )

    # As the decoder RNN's input, repeatedly provide with the last output of
    # RNN for each time step. Repeat 'DIGITS + 1' times as that's the maximum
    # length of output, e.g., when DIGITS=3, max output is 999+999=1998.
    model.add(RepeatVector(MAX_ANSWER_LENGTH))

    # The decoder RNN could be multiple layers stacked or a single layer.

    for _ in range(num_decoder_layers):

        # By setting return_sequences to True, return not only
        # the last output but all the outputs so far in the form of
        # (num_samples, timesteps, output_dim).
        # This is necessary as TimeDistributed in the below expects
        # the first dimension to be the timesteps.

        model.add(RNN(hidden_size, return_sequences=True))

    # Apply a dense layer to the every temporal slice of an input.
    # For each of step of the output sequence, decide which character
    # should be chosen.
    model.add(
        TimeDistributed(
            Dense(NUM_CHARS, activation='softmax')
        )
    )

    model.compile(
        loss = 'categorical_crossentropy',
        optimizer = 'adam',
        metrics = ['accuracy'],
    )

    return model


def build_model(batch_size, encoding_size = 128, hidden_size = 128, num_decoder_layers = 1):

    # Try replacing GRU, or SimpleRNN.
    RNN = LSTM
    RNNCell = LSTMCell

    print('Building model')

    # "Encode" the input sequence using an RNN, producing an output of 
    # HIDDEN_SIZE. Note: In a situation where your input sequences have a
    # variable length, use input_shape=(None, num_feature).

    input_layer = Input(shape=(MAX_QUESTION_LENGTH, NUM_CHARS))
    encoder_layer = RNN(encoding_size)(input_layer)

    # As the decoder RNN's input, repeatedly provide with the last output of
    # RNN for each time step. Repeat 'DIGITS + 1' times as that's the maximum
    # length of output, e.g., when DIGITS=3, max output is 999+999=1998.
    hidden_layer = RepeatVector(MAX_ANSWER_LENGTH)(encoder_layer)

    # The decoder RNN could be multiple layers stacked or a single layer.

    # By setting return_sequences to True, return not only
    # the last output but all the outputs so far in the form of
    # (num_samples, timesteps, output_dim).
    # This is necessary as TimeDistributed in the below expects
    # the first dimension to be the timesteps.

    for _ in range(num_decoder_layers):
        hidden_layer = RNN(hidden_size, return_sequences=True)(hidden_layer)

    # Apply a dense layer to the every temporal slice of an input.
    # For each of step of the output sequence, decide which character
    # should be chosen.
    output_layer = TimeDistributed(
        Dense(NUM_CHARS, activation='softmax')
    )(hidden_layer)

    model = Model(inputs = input_layer, outputs = output_layer)

    model.compile(
        loss = 'categorical_crossentropy',
        optimizer = 'adam',
        metrics = ['accuracy'],
    )

    return model


def make_one_prediction(model, item):

    # make it a one-item batch
    item_batch = item.reshape(1, *item.shape)

    # feed it through the model
    logits_batch = model.predict(item_batch)

    # unwrap the batch nonsense
    assert len(logits_batch) == 1
    [logits] = logits_batch

    # find the index of the largest prediction
    # prediction = np.argmax(logits, axis = -1)

    return logits


def write_log_message(questions, answers_pred, answers_true):

    triples = zip(questions, answers_pred, answers_true)

    for question, answer_pred, answer_true in triples:

        question = question[::-1] if REVERSE_QUESTIONS else question

        we_got_it = (answer_pred == answer_true)

        if we_got_it:
            color_emoji = f"{colors.green}☑{colors.end}"
        else:
            color_emoji = f"{colors.red}☒{colors.end}"

        messages = [
            f'Q: {question}',
            f'A: {answer_true}',
            color_emoji,
            answer_pred
        ]

        message = ' '.join(messages)

        print(message)

# clear && echo -e '1+1=2\n2+4=5\n4=1+3\n7+2=9\n2+7=9\n7=3+4\n9=4+5\n4+2=6\n6+2=8\n4+1=5\n6=1+5' | sed -e 's@0@令@g' -e 's@1@以@g' -e 's@2@兒@g' -e 's@3@三@g' -e 's@4@死@g' -e 's@5@無@g' -e 's@6@柳@g' -e 's@7@其@g' -e 's@8@巴@g' -e 's@9@就@g' -e 's@+@石@g' -e 's@=@是@g'

# All the numbers, plus ops, and a space for padding.
#chars = '0123456789+*- '
#chars = '0123456789+- '
chars = '令億兒散死無流起巴酒石+- '
representation = OneHotRepresentation(chars)
NUM_CHARS = len(chars)

# Parameters for the model and dataset.
DIGITS = 3
BATCH_SIZE = 128
TRAINING_SIZE = 20_000
REVERSE_QUESTIONS = True
ENCODING_SIZE = 256
HIDDEN_SIZE = 128
NUM_DECODER_LAYERS = 2

ops_dict = {}
if '+' in chars:
    ops_dict['+'] = lambda a, b: a + b
if '-' in chars:
    ops_dict['-'] = lambda a, b: a - b
if '*' in chars:
    ops_dict['*'] = lambda a, b: a * b

# Maximum length of an int is DIGITS.
# Maximum length of input is 'int+int' (e.g., '345+678').
MAX_QUESTION_LENGTH = (2 * DIGITS) + 1 
MAX_ANSWER_LENGTH   = (2*DIGITS) if '*' in ops_dict else (DIGITS + 1)

questions, answers = generate_questions(
    ops_dict,
    TRAINING_SIZE,
    MAX_QUESTION_LENGTH,
    DIGITS,
    REVERSE_QUESTIONS,
)

x, y = vectorize_questions(questions, answers)

x_train, x_val, y_train, y_val = train_test_split(x, y)

print('All Data:')
print(f" * x shape: {x.shape}")
print(f" * y shape: {y.shape}")
print()

print('Training Data:')
print(f" * x_train shape: {x_train.shape}")
print(f" * y_train shape: {y_train.shape}")
print()

print('Validation Data:')
print(f" * x_val shape: {x_val.shape}")
print(f" * y_val shape: {y_val.shape}")
print()

model = build_model(
    batch_size = BATCH_SIZE,
    encoding_size = ENCODING_SIZE,
    hidden_size = HIDDEN_SIZE,
    num_decoder_layers = NUM_DECODER_LAYERS,
)

model.summary()

# Training loop
for iteration in range(200):

    print(f'Iteration: {iteration}')

    model.fit(
        x_train,
        y_train,
        batch_size = BATCH_SIZE,
        epochs = 1,
        validation_data = (x_val, y_val),
        verbose = False,
    )

    # test the model on 10 random items from the validation set
    idxs = np.random.randint(0, len(x_val), size = 10)
    encoded_questions    = x_val[idxs]
    encoded_answers_true = y_val[idxs]

    encoded_answers_pred = model.predict(encoded_questions)

    questions    = [representation.decode(eq) for eq in encoded_questions]
    answers_true = [representation.decode(ea) for ea in encoded_answers_true]
    answers_pred = [representation.decode(ea) for ea in encoded_answers_pred]

    write_log_message(questions, answers_pred, answers_true)

    print('='*65)



