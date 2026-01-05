#!/usr/bin/env python3

"""
The effect of a skewed distribution on significance tests.
"""

import numpy as np
import pandas as pd
import seaborn as sns
import tensorflow as tf
import matplotlib.pyplot as plt
from scipy.stats import ttest_1samp
from functools import reduce

def coin(p = 0.5, n = 1):
    return np.random.binomial(n = n, p = p)

def true_distribution(
        left_params  = (-1, 1),
        right_params = (+1, 1),
        left_prob = None,
        right_prob = None,
        n = 1,
    ):
    left_mean, left_std = left_params
    right_mean, right_std = right_params

    ret = np.zeros(n)
    for i in range(n):
        if coin(p = right_prob):
            val = np.random.normal(loc=right_mean, scale=right_std, size=1)
        else:
            val = np.random.normal(loc=left_mean, scale=left_std, size=1)
        ret[i] = val
    return ret


def run_experiments(left_mean, right_mean, left_std=1, right_std=1, left_prob=None, right_prob=None):

    tests = []
    num_experiments_per_level = 200
    min_num_datapoints_per_experiment = 2
    max_num_datapoints_per_experiment = 100

    # two modes: one is frequent and unextreme, the other is infrequent and extreme.
    if (left_prob is None) and (right_prob is None):
        left_prob  = abs(right_mean) / (abs(right_mean) + abs(left_mean))
        right_prob = abs(left_mean)  / (abs(right_mean) + abs(left_mean))
    elif (left_prob is None) and (right_prob is not None):
        left_prob = 1 - right_prob
    elif (left_prob is not None) and (right_prob is None):
        right_prob = 1 - left_prob
    else:
        if (left_prob + right_prob) != 1.0:
            raise ValueError(f"Left prob and right prob do not sum to one")

    percent_significant_history = {}
    all_data = []
    all_means = []
    from collections import defaultdict
    all_experiment_ps = defaultdict(list)

    #true_mean = left_prob*left_mean + right_prob*right_mean
    true_mean = 0

    for num_datapoints_per_experiment in range(min_num_datapoints_per_experiment, max_num_datapoints_per_experiment):

        experiment_ps = []
        experiment_means = []
        experiment_data = []

        for experiment in range(num_experiments_per_level):

            data = true_distribution(
                left_params = (left_mean, left_std),
                right_params = (right_mean, right_std),
                left_prob  = left_prob,
                right_prob = right_prob,
                n = num_datapoints_per_experiment,
            )

            # plt.hist(data, bins = 100)

            t, p = ttest_1samp(data, true_mean)

            experiment_ps.append(p)
            all_experiment_ps[num_datapoints_per_experiment].append(p)

            experiment_means.append(data.mean())
            experiment_data.append(data)
            all_data += list(data)

        all_means += [np.mean(d) for d in experiment_data]

        significant = [p for p in experiment_ps if p <= 0.05]
        percent_significant = len(significant)/len(experiment_ps)
        N = num_datapoints_per_experiment
        percent_significant_history[N] = percent_significant
        print(f"At N = {N}, percent_significant is {percent_significant:.2f}")

        min_p = np.min(experiment_ps)
        max_p = np.max(experiment_ps)
        p = np.mean(experiment_ps)
        m = np.mean(experiment_means)

        tests.append((N, p, min_p, max_p, m))

        print(f"Finished experiment {N:05d}")

    Ns, ps, min_ps, max_ps, ms = zip(*tests)

    fig, axes = plt.subplots(figsize = (10, 10), nrows = 2, ncols = 2)
    fig.subplots_adjust(hspace = 0.5)

    minus_one_sigma_ps = [max(0, p - np.std(ps)) for p in ps]
    plus_one_sigma_ps  = [min(1, p + np.std(ps)) for p in ps]

    axes[0,0].plot(Ns, ps)
    axes[0,0].fill_between(Ns, min_ps, max_ps, color = 'b', alpha = 0.1)
    axes[0,0].fill_between(Ns, minus_one_sigma_ps, plus_one_sigma_ps, color = 'g', alpha = 0.3)

    axes[0,0].axhline(0.05, linestyle = '--', color = 'k', alpha = 0.5)
    axes[0,0].set_xlabel("Num data points in experiment.")
    axes[0,0].set_title("Mean p value for experiments.")

    scatter_ps_x = []
    scatter_ps_y = []
    for k, vs in all_experiment_ps.items():
        for v in vs:
            scatter_ps_x.append(k)
            scatter_ps_y.append(v)

    axes[0,0].scatter(scatter_ps_x, scatter_ps_y, s = 3, c = 'r', alpha = 0.05)

    axes[0,1].plot(Ns, ms)
    axes[0,1].set_xlabel("Num data points in experiment.")
    axes[0,1].set_title("Sample mean.")

    all_means = [x for x in all_means if (x == x) and abs(x) < float('inf')]
    axes[1,0].hist(all_means, bins = 100)
    axes[1,0].set_xlim((min(all_means), max(all_means)))
    axes[1,0].set_title("Experiment means")

    items = sorted(percent_significant_history.items())
    xs = [x[0] for x in items]
    ys = [x[1] for x in items]
    axes[1,1].plot(xs, ys)
    axes[1,1].axhline(0.05, linestyle = '--', color = 'k', alpha = 0.5)
    axes[1,1].set_ylim((0.0, 1.0))
    axes[1,1].set_title("Percent of significant experiments.")

    overall_mean = np.mean(all_data)
    overall_std  = np.std(all_data)
    t, p = ttest_1samp(all_data, 0.0)
    plt.suptitle(
        f"Rejecting the null when it's the best hypothesis.\n"
        f"Overall: μ = {overall_mean:.04f}, σ = {overall_std:.04f}, p = {p:.04f}\n"
    )

    plt.show()


#run_experiments(left_mean = -1, right_mean = +1)
#run_experiments(left_mean = -1, right_mean = +20, right_prob=0.01)

run_experiments(left_mean = -1, right_mean = +100)
