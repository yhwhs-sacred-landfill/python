#!/usr/bin/env python3

import types
import tensorflow as tf
import tensorflow_datasets as tfds

features = tfds.features.FeaturesDict({
    'input': tfds.features.Image(),
    'output': tf.int32,
})

person_spec = {
    'id': int,
    'name': str,
    'age': float,
    'sex': str,
    'knows': list[int],
}

person_1 = {
    'id': 0,
    'name': 'John Smith',
    'age': 33.3,
    'sex': 'M',
    'knows': [1, 2],
}

person_2 = {
    'id': 1,
    'name': 'Boopy Dingdong',
    'age': 26.9,
    'sex': 'F',
    'knows': [0],
}

person_3 = {
    'id': 2,
    'name': 'Hotdog Jefferson',
    'age': 42.69,
    'sex': 'M',
    'knows': [0],
}

py_type_to_tf_type = {
    int:    tf.int64,
    float:  tf.float32,
    str:    tf.string,
}

def tf_type(t):
    return py_type_to_tf_type[t]

def tf_ragged_feature_type(t):
    return tf.io.RaggedFeature(tf_type(t))

def tf_spec(spec):
    return {k: tf_ragged_feature_type(t) for k,t in spec.items()}

def int_feature(values):
    return tf.train.Feature(
        int64_list=tf.train.Int64List(value=values)
    )

def float_feature(values):
    return tf.train.Feature(
        float_list=tf.train.FloatList(value=values)
    )

def bytes_feature(values):
    return tf.train.Feature(
        bytes_list=tf.train.BytesList(value=values)
    )

def compile_features(objs, spec):

    fdict = {}
    for f_name, f_type in spec.items():

        values = [obj[f_name] for obj in objs]

        if f_type == int:
            fdict[f_name] = int_feature(values)
        elif f_type == str:
            values = [value.encode() for value in values]
            fdict[f_name] = bytes_feature(values)
        elif f_type == float:
            fdict[f_name] = float_feature(values)
        elif type(f_type) is types.GenericAlias and f_type.__origin__ is list:
            #[v_type] = f_type.__args__
            #key = f"{f_name}_values"
            #for v in values:
            #    fs = tf.train.Features(feature={key: int_feature(v)})
            #    fss.append(fs)
            print('Skipping list for now')
        else:
            raise TypeError(f_type)

    features = tf.train.Features(feature=fdict)
    return features

people = [person_1, person_2, person_3]
features = compile_features(people, person_spec)
example = tf.train.Example(features=features)
serial = example.SerializeToString()

fs1 = tf.train.Features(
    feature={
        'a': int_feature([1,2,3]),
        'b': float_feature([42.0, 69.0]),
    }
)
fs2 = tf.train.Features(
    feature={
        'a': int_feature([1,2,3]),
        'b': float_feature([42.0, 69.0]),
    }
)

fl1 = tf.train.FeatureList(feature=[
    int_feature([1,2,3]),
    float_feature([42.0, 69.0]),
])

fl2 = tf.train.FeatureList(feature=[
    int_feature([6,7,8]),
    float_feature([420.0, 690.0]),
])

fls = tf.train.FeatureLists(feature_list=[fl1, fl2])

#parsed = tf.io.parse_example(serial, features=tf_spec(person_spec))

# tfds.features.Tensor(shape=(3,10), dtype=tf.int64)

@tf.function
def foo(data):
    output = tf.SomeKindOfDict()
    for ticker in data:
        features = ticker['features']
        opinions = ticker['opinions']
        if func(opinions):
            output[ticker] = M @ features
    return output



