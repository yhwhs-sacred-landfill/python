#!/usr/bin/python3 -B

import os
import io
import re
import sys
import glob
import gzip
import time
import json
import pickle
import shutil
import pathlib
import requests
import datetime
import itertools
import functools
import contextlib
import subprocess
import numpy as np
import pandas as pd
import multiprocessing as mp

if os.getenv("TERM") != "linux":
    import matplotlib.pyplot as plt

if False:
    import tensorflow as tf

import scipy.stats

from operator import or_
from operator import and_
from operator import sub
from operator import add

from pathlib import Path
from functools import wraps
from functools import reduce
from functools import partial
from functools import lru_cache
from collections import defaultdict

def wget(url, output_path=None):
    content = requests.get(url).content.decode()
    if output_path is not None:
        dirname = os.path.dirname(output_path)
        os.makedirs(dirname, exist_ok=True)
        with open(output_path, 'w') as fp:
            fp.write(content)
    return content

def secs(duration_string):
    mins, secs = map(float, duration_string.split(':'))
    return 60*mins + secs

def import_from_stdlib(name):
    import types # will use this to determine stdlibdir too
    result = types.ModuleType(name)

    stdlibdir, _ = os.path.split(types.__file__)
    pyfile = os.path.join(stdlibdir, name + '.py')
    with open(pyfile) as f:
        src = f.read()
    co_module = compile(src, pyfile, 'exec', dont_inherit=True)
    exec(co_module, result.__dict__)

    return result


def import_from_string(code, name='<module>'):
    import types
    module = types.ModuleType(name)
    co_module = compile(code, __name__, 'exec')
    exec(co_module, module.__dict__)
    return module


def monkeypatch_pandas():

    # https://github.com/pandas-dev/pandas/issues/34850

    import matplotlib.dates as mpl_dates
    import numpy as np
    import pandas as pd

    from pandas.core.dtypes.common import is_datetime64_ns_dtype
    from pandas.core.dtypes.generic import ABCSeries
    from pandas.core.index import Index


    def my_dt_to_float_ordinal(dt):
        """
        Convert :mod:`datetime` to the Gregorian date as UTC float days,
        preserving hours, minutes, seconds and microseconds.  Return value
        is a :func:`float`.
        """
        if (isinstance(dt, (np.ndarray, Index, ABCSeries)
                       ) and is_datetime64_ns_dtype(dt)):
            base = mpl_dates.EPOCH_OFFSET + np.asarray(dt.asi8 / 1.0E9) / mpl_dates.SEC_PER_DAY
        else:
            base = mpl_dates.date2num(dt)
        return base

    import pandas.plotting._matplotlib.converter
    pandas.plotting._matplotlib.converter._dt_to_float_ordinal = my_dt_to_float_ordinal



###############
### aliases ###
###############

today = datetime.date.today
now = datetime.datetime.now

dn = dirname = os.path.dirname
bn = basename = os.path.basename


def reduce_add(iterables):
    return reduce(add, iterables)


def reduce_or(iterables):
    return reduce(or_, iterables)


def reduce_and(iterables):
    return reduce(and_, iterables)


def trues(iterable):
    cls = type(iterable)
    return cls(filter(bool, iterable))


def tolines(iterable, output_path):
    with open(output_path, "w") as fp:
        fp.write("\n".join(iterable))


def page_to_soup(page, parser="html.parser"):
    import bs4
    return bs4.BeautifulSoup(page, parser)


def download(url, binary=False, soup=False):

    user_agent = (
        "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_9_3) "
        "AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/35.0.1916.47 Safari/537.36"
    )

    headers = {"User-Agent": user_agent}

    def _download(url, binary):
        response = requests.get(url, headers=headers)
        content = response.content
        return content if binary else content.decode()

    prefixes = ("", "http://", "https://")
    prefixes = reversed(prefixes) if "://" not in url else prefixes

    for prefix in prefixes:
        try:
            result = _download(f"{prefix}{url}", binary)
            break
        except:
            pass
    else:
        raise RuntimeError(f"failed to download url: {url}")

    return result if not soup else page_to_soup(result)


###############
### general ###
###############


def sigmoid(x, loc=0, scale=1, ymax=1, ymin=0):
    return ymin + (ymax - ymin) * standard_sigmoid((x - loc) / scale)


def standard_sigmoid(x):
    return (1 / 2) * (1 + np.tanh(x))


def onehot(y):
    # TODO: Generalize this using tensorflow's version
    from sklearn.preprocessing import OneHotEncoder

    ohe = OneHotEncoder(categories=[range(len(set(y)))], sparse=False)
    one_hot_data = ohe.fit_transform(y.reshape(-1, 1))
    return one_hot_data


def parmap(fn, iterable, *, num_cores=mp.cpu_count()):
    """ Parallel map operation. """
    with mp.Pool(num_cores) as pool:
        results = pool.map(fn, iterable)
    return results


def chunked(iterable, n):
    """ Breaks an iterable into chunks of size n. """
    take = lambda n, iterable: list(itertools.islice(iterable, n))
    return iter(functools.partial(take, n, iter(iterable)), [])


def xc0(s):
    """ Set the system clipboard contents to the string s. """
    if not shutil.which("xsel"):
        raise RuntimeError("Please install xsel.")
    pipe = subprocess.Popen(["xsel", "-ipb"], stdin=subprocess.PIPE)
    pipe.communicate(input=s.encode())


def xc(s):
    """ Set the system clipboard contents to the string s. """
    import os
    import shutil

    if not shutil.which("xclip"):
        raise RuntimeError("Please install xclip.")
    os.system(f"echo -n '{s}' | xclip -selection p")
    os.system(f"echo -n '{s}' | xclip -selection c")


def sort_files_by_time(filelist, mode="c"):

    """
        Sort file list by modified, accessed, or changed time.

        mtime (modification time): time the contents changed.
        does not include changes to metadata or permissions.

        atime (access time): time the file was last accessed.

        ctime (change time): time anything about a file last
        changed, except its access time.
    """

    if mode not in "cma":
        raise ValueError(
            "Mode argument must be one of:\n"
            " * 'c': sort by created time.\n"
            " * 'm': sort by modified time.\n"
            " * 'a': sort by accessed time.\n"
        )
    st_xtime = f"st_{mode}time"
    sort_fn = lambda f: getattr(os.stat(f), st_xtime)
    return sorted(filelist, key=sort_fn)


def geometric_series(r, a=1, n=None, k_start=0):
    if n is None and abs(r) >= 1:
        raise ValueError(f"Infinite geometric series diverge for r >= 1")
    if n is None and abs(r) < 1:
        return a / (1 - r)
    else:
        s_k_minus_one = (
            0 if k_start == 0 else geometric_series(r, a=a, n=k_start, k_start=0)
        )
        return (a * (1 - r ** (n + 1)) / (1 - r)) - s_k_minus_one


def redis_connect(host="localhost", port=6379, password=""):

    import redis

    r = redis.StrictRedis(
        host=host, port=port, password=password, decode_responses=True
    )

    return r


###################
### ml datasets ###
###################


def load_image_dataset(name, subtract_pixel_mean=False, verbose=False):

    import numpy as np
    import tensorflow as tf

    dataset = getattr(tf.keras.datasets, name)

    (x_train, y_train), (x_test, y_test) = dataset.load_data()

    # Input image dimensions.
    input_shape = x_train.shape[1:]

    # Normalize data.
    x_train = x_train.astype("float32") / 255
    x_test = x_test.astype("float32") / 255

    # If subtract pixel mean is enabled
    if subtract_pixel_mean:
        x_train_mean = np.mean(x_train, axis=0)
        x_train -= x_train_mean
        x_test -= x_train_mean

    if verbose:
        print(f"x_train shape: {x_train.shape}")
        print(f"y_train shape: {y_train.shape}")
        print(f"num train samples: {x_train.shape[0]}")
        print(f"num test samples: {x_test.shape[0]}")

    num_classes = len(set(y_train.ravel()))

    # Convert class vectors to binary class matrices.
    y_train = tf.keras.utils.to_categorical(y_train, num_classes)
    y_test = tf.keras.utils.to_categorical(y_test, num_classes)

    return (x_train, y_train), (x_test, y_test)


def load_mnist(subtract_pixel_mean=False, verbose=False):
    return load_image_dataset(
        "mnist", subtract_pixel_mean=subtract_pixel_mean, verbose=verbose
    )


def load_cifar10(subtract_pixel_mean=False, verbose=False):
    return load_image_dataset(
        "cifar10", subtract_pixel_mean=subtract_pixel_mean, verbose=verbose
    )


def load_cifar100(subtract_pixel_mean=False, verbose=False):
    return load_image_dataset(
        "cifar100", subtract_pixel_mean=subtract_pixel_mean, verbose=verbose
    )


def load_fashion_mnist(subtract_pixel_mean=False, verbose=False):
    return load_image_dataset(
        "fashion_mnist", subtract_pixel_mean=subtract_pixel_mean, verbose=verbose
    )


def plot_mnist(images_per_row=10):
    plot_image_dataset("mnist", images_per_row=images_per_row)


def plot_cifar10(images_per_row=10):
    plot_image_dataset("cifar10", images_per_row=images_per_row)


def plot_cifar100(images_per_row=10):
    plot_image_dataset("cifar100", images_per_row=images_per_row)


def plot_fashion_mnist(images_per_row=10):
    plot_image_dataset("fashion_mnist", images_per_row=images_per_row)


def plot_image_dataset(dataset_name, images_per_row=10):

    import sys
    import numpy as np
    import matplotlib.pyplot as plt

    load_dataset = globals()[f"load_{dataset_name}"]

    (x_train, y_train), (x_test, y_test) = load_dataset()

    n = images_per_row
    X = x_train[: n ** 2]
    n_by_n = np.array(np.split(X, n))
    M = np.concatenate(np.concatenate(n_by_n, axis=1), axis=1)

    cmap = plt.cm.gray if (len(x_train.shape) == 3) else None

    plt.imshow(M, interpolation="bilinear", cmap=cmap)
    plt.axis("off")
    plt.show()


##################
### tensorflow ###
##################


def tf_image_file_to_tensor(
    file_name, input_height=300, input_width=300, input_mean=0, input_std=255
):

    input_name = "file_reader"
    output_name = "normalized"

    file_reader = tf.read_file(file_name, input_name)

    if file_name.endswith(".png"):
        image_reader = tf.image.decode_png(file_reader, channels=3, name="png_reader")

    elif file_name.endswith(".gif"):
        image_reader = tf.squeeze(tf.image.decode_gif(file_reader, name="gif_reader"))

    elif file_name.endswith(".bmp"):
        image_reader = tf.image.decode_bmp(file_reader, name="bmp_reader")

    else:
        image_reader = tf.image.decode_jpeg(file_reader, channels=3, name="jpeg_reader")

    float_caster = tf.cast(image_reader, tf.float32)
    dims_expander = tf.expand_dims(float_caster, 0)
    resized = tf.image.resize_bilinear(dims_expander, [input_height, input_width])
    normalized = tf.divide(tf.subtract(resized, [input_mean]), [input_std])

    sess = tf.get_default_session()

    if sess is None:
        sess = tf.InteractiveSession()

    result = sess.run(normalized)

    return result


def tf_tensor_to_image_file(tensor, filename):
    # may need to call 255 * tensor.squeeze()
    # before feeding in the image tensor.
    tf_string = tf.image.encode_jpeg(tensor)
    with tf_string.graph.as_default():
        with tf.Session() as sess:
            with tf.gfile.GFile(filename, "wb") as fp:
                fp.write(sess.run(tf_string))


def tf_add_dummy_ops():
    a = tf.constant(5, name="a")
    b = tf.constant(6, name="b")
    c = tf.add(a, b, name="c")
    return


def tf_normalize(tensor, eps=1e-8):
    safe_norm = tf.norm(tensor) + eps
    return tf.divide(tensor, safe_norm)


def tf_cos_theta(a, b):
    return tf.reduce_sum(tf_normalize(a) * tf_normalize(b))


def tf_pearsonr(a, b):
    mean_a = tf.reduce_mean(a)
    mean_b = tf.reduce_mean(b)
    return tf.reduce_sum(tf_normalize(a - mean_a) * tf_normalize(b - mean_b))


####################
### data science ###
####################


def load_eudata():
    import pandas as pd

    CSV_PATH = os.path.join(os.getenv("LIFE"), "eudata.csv")
    df = pd.read_csv(CSV_PATH)
    df.index = df["name"]
    del df["name"]
    return df


def zscore_dataframe(df):
    import pandas as pd

    for column in df.columns:
        df[column] = (df[column] - df[column].mean()) / df[column].std()
    return df


##############
### av lab ###
##############


def get_gpu_util():
    gpu = (
        os.popen("""nvidia-smi | head -n 9 | tail -1 | tr -s ' ' | cut -d ' ' -f 13""")
        .read()
        .strip()
    )
    return gpu


def time_is_greater(time_a, time_b):
    """ This is the "greater than" operator for time objects,
        under the assumption that they occur within the same day.
        By default this is defined for dates and for datetimes but
        not for times, since the operation is not defined unless we
        make the additional assumption of same day occurrence.
    """
    a = datetime.datetime(1900, 1, 1, time_a.hour, time_a.minute, time_a.second)
    b = datetime.datetime(1900, 1, 1, time_b.hour, time_b.minute, time_b.second)
    return a > b


def time_is_greater_or_equal(time_a, time_b):
    return (time_a == time_b) or time_is_greater(time_a, time_b)


def get_columns(df):
    return [df[c] for c in df.columns]


def infer_splits(ticker, column="close", start_date=None, end_date=None):

    from sklearn.linear_model import RANSACRegressor
    from sklearn.linear_model import LinearRegression

    adjusted = load_daily(ticker, adjusted=True)
    unadjusted = load_daily(ticker, adjusted=False)
    adjusted.columns = [f"adjusted_{c}" for c in adjusted.columns]
    unadjusted.columns = [f"unadjusted_{c}" for c in unadjusted.columns]

    df = pd.concat([adjusted, unadjusted], axis=1)
    volumes = df.filter(regex="volume", axis=1).astype(int)
    df[volumes.columns] = volumes
    df = df.loc[start_date:end_date]

    df_cols = df.filter(regex=f"{column}", axis=1)
    ps = df_cols.pct_change().iloc[1:]

    xs = ps[[f"adjusted_{column}"]]
    ys = ps[f"unadjusted_{column}"]

    model = RANSACRegressor(
        base_estimator=LinearRegression(), residual_threshold=0.20, max_trials=100,
    )

    model.fit(xs, ys)

    x_inliers = xs[model.inlier_mask_]
    y_inliers = ys[model.inlier_mask_]

    x_outliers = xs[~model.inlier_mask_]
    y_outliers = ys[~model.inlier_mask_]

    a_col = f"adjusted_{column}_ps"
    u_col = f"unadjusted_{column}_ps"

    splits = pd.concat([x_outliers, y_outliers], axis=1)
    splits.columns = (a_col, u_col)

    inlier_frac = len(y_inliers) / (len(y_inliers) + len(y_outliers))
    if inlier_frac < 0.99:
        raise RuntimeWarning(
            f"Split inference gave a suspiciously large number of splits."
        )
        print(splits)

    return splits


def join(*args, dropna_axis=None):
    # handle both single iterables and arbitrary numbers of arguments
    if len(args) == 1:
        args = args[0]
    df = pd.concat(args, axis=1)
    df = df.dropna(axis=0, thresh=1)  # drop only totally empty rows
    if dropna_axis is not None:
        df = df.dropna(axis=dropna_axis)
    return df


def color_palette(palette="coolwarm", n=None):
    import seaborn as sns

    if n is None:
        sns.set_palette(sns.color_palette(palette))
    else:
        sns.set_palette(sns.color_palette(palette, n))


def fillna_only_at_boundaries(df, fill_start=0, fill_end=0):

    for col in df.columns:
        s = df[col]
        first_index = s.first_valid_index()
        last_index = s.last_valid_index()

        if fill_start == "ffill":
            A = s[:first_index].ffill()
        else:
            A = s[:first_index].fillna(fill_start)

        s.loc[A.index] = A.values

        if fill_end == "ffill":
            B = s[last_index:].ffill()
        else:
            B = s[last_index:].fillna(fill_end)

        s.loc[B.index] = B.values

        df[col] = s

    return df


def scatter(df, a=None, b=None, alpha=0.2, ax=None, **kwargs):

    if len(df.columns) != 2:
        if a is None and b is None:
            raise ValueError(f"df must have 2 columns if a & b not specified.")
        else:
            pass  # a & b specified
    else:
        a, b = df.columns

    if ax is not None:
        df.plot(ax=ax, kind="scatter", x=a, y=b, alpha=alpha, **kwargs)
    else:
        ax = plt.axes()
        df.plot(ax=ax, kind="scatter", x=a, y=b, alpha=alpha, **kwargs)

    ax.axvline(0.0, linestyle="--", color="k", alpha=0.3)
    ax.axhline(0.0, linestyle="--", color="k", alpha=0.3)


##############
### colors ###
##############

_color_code = """
black  = "\033[01;30m"
red    = "\033[01;31m"
green  = "\033[01;32m"
yellow = "\033[01;33m"
blue   = "\033[01;34m"
purple = "\033[01;35m"
cyan   = "\033[01;36m"
gray   = "\033[01;37m"
white  = "\033[01;39m"

light_black  = "\033[00;30m"
light_red    = "\033[00;31m"
light_green  = "\033[00;32m"
light_yellow = "\033[00;33m"
light_blue   = "\033[00;34m"
light_purple = "\033[00;35m"
light_cyan   = "\033[00;36m"
light_gray   = "\033[00;37m"
light_white  = "\033[00;39m"

end = "\033[00m"
"""


class _colors:
    def __init__(self):
        exec(_color_code, self.__dict__)

    def __getitem__(self, item):
        return getattr(self, item)


colors = _colors()

# export color names as module scope variables
exec(_color_code, globals())


def get_cmap(num_colors, name="hsv"):
    import matplotlib.pyplot as plt

    """ Returns a function that maps each index in 0, 1, ..., n-1
    to a distinct RGB color. The keyword argument name must be
    a standard matplotlib colormap name."""
    return plt.cm.get_cmap(name, num_colors)


#############
### debug ###
#############


class debug_groupby:
    def __init__(self):
        self.called = False

    def __call__(self, group):
        if not self.called:
            __import__("IPython").embed()
        self.called = True
        return 42


def debug_entry_and_exit(f):

    """ A decorator that logs entry and exit. """

    from functools import wraps

    @wraps(f)
    def F(*args, **kwargs):
        print(f"Entering {f.__qualname__}")
        result = f(*args, **kwargs)
        print(f"Leaving  {f.__qualname__}")
        return result

    return F


def debug_methods(cls):

    """ A class decorator that logs entry and exit
        for every method of the class it decorates.
    """

    for key, value in cls.__dict__.items():
        if callable(value):
            setattr(cls, key, debug_entry_and_exit(value))
    return cls


############
### misc ###
############


def reprexec(f):
    class repr_exec:
        def __call__(self):
            return f()

        def __repr__(self):
            ret = self()
            return str(ret)

    return repr_exec()



