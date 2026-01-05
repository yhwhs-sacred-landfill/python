#!/usr/bin/python3

import numpy as np
from operator import add
from operator import mul
from functools import reduce
from scipy.stats import distributions


def _mp_estimate_stochastic_complexity(left, right, n, family, unif):
    dist_family = getattr(distributions, family)
    xn = np.random.uniform(left, right, size = n)
    params = dist_family.fit(xn)
    dist = dist_family(*params)

    #pdf_heights = [dist.pdf(x)/unif.pdf(x) for x in xn]
    pdf_heights = [dist.pdf(x) for x in xn]
    Z = np.sum(pdf_heights)
    probs = [p/Z for p in pdf_heights]
    #pdf_heights = [dist.pdf(x) for x in xn]
    #pdf_heights = make_distribution(dist, xn)

    #log_p_xn_given_mle = reduce(add, np.log2(pdf_heights))
    #log_p_xn_given_mle = np.mean(-np.log(probs))
    p_xn_given_mle = np.multiply(probs)
    return p_xn_given_mle


def make_distribution(dist, xs):
    raw_ps = [dist.pdf(x) for x in xs]
    normalization = np.sum(raw_ps)
    return [raw_p/normalization for raw_p in raw_ps]

class Observations:

    def __init__(self, data, weber=1):
        self.data = data
        self._weber = weber

        def log(x): return np.log(x)/np.log(self.base)
        self.log = log

        self._run_tests()

    def _run_tests(self):
        assert self.lower <= self.min
        assert self.min <= self.max
        assert self.max <= self.upper

    def represent(self, x):
        if x == 0:
            return x
        sign = np.sign(x)
        log_val = self.log(sign * x)
        hi_power = np.ceil(log_val)
        lo_power = np.floor(log_val)
        hi_diff = abs(log_val - hi_power)
        lo_diff = abs(log_val - lo_power)
        if hi_diff < lo_diff:
            representation = sign * (self.base ** hi_power)
        else:
            representation = sign * (self.base ** lo_power)
        return representation

    def represent_window(self, x):
        if x == 0:
            return (x, x)
        sign = np.sign(x)
        log_val = self.log(sign * x)
        hi_power = np.ceil(log_val)
        lo_power = np.floor(log_val)
        hi_representation = sign * (self.base ** hi_power)
        lo_representation = sign * (self.base ** lo_power)
        return tuple(sorted([lo_representation, hi_representation]))

    @property
    def weber(self):
        return self._weber

    @property
    def base(self):
        return 1 + self._weber

    @property
    def min(self):
        return np.min(self.data)

    @property
    def max(self):
        return np.max(self.data)

    @property
    def lower(self):
        a, b = self.represent_window(self.min)
        return a

    @property
    def upper(self):
        a, b = self.represent_window(self.max)
        return b

    @property
    def sample_space(self):
        return (self.lower, self.upper)

    @property
    def uniform(self):
        left = self.lower
        right = self.upper
        dist = distributions.uniform(loc=left, scale=right-left)
        return dist

    def relative_entropy(self, dist, reverse=False):
        """
            The empirical relative entropy of `dist` over
            the weberized uniform for the observed data.

            If this is positive, then `dist` is a better
            fit than the canonical uniform distribution.
        """
        unif = self.uniform
        xs = self.data
        if not reverse:
            #probs = make_distribution(dist, xs)
            #relative_entropies = np.log2(probs)
            raw_probs = [dist.pdf(x)/unif.pdf(x) for x in xs]
            Z = np.sum(raw_probs)
            probs = [p/Z for p in raw_probs]
            #relative_entropies = -np.log2(probs)
            relative_entropies = -np.log2(probs)
            #relative_entropies = -np.log2(dist.pdf(xs))
        else:
            relative_entropies = -np.log2(unif.pdf(xs)/dist.pdf(xs))
        return np.mean(relative_entropies)

    def relative_entropies(self, families):
        dists = self.get_dists(families)
        rel_ents = {
            family : self.relative_entropy(dist)
            for family, dist in dists.items()
        }
        return rel_ents

    def get_params(self, family):
        dist_family = getattr(distributions, family)
        params = dist_family.fit(self.data)
        return params

    def get_dist(self, family):
        dist_family = getattr(distributions, family)
        params = dist_family.fit(self.data)
        dist = dist_family(*params)
        return dist

    def get_dists(self, families):
        return {family : self.get_dist(family) for family in families}


    def stochastic_complexity(self, family, n=None, iterations=1):

        if n is None:
            n = len(self.data)

        dist_family = getattr(distributions, family)
        left = self.min
        right = self.max
        unif = self.uniform

        args = [(left, right, n, family, unif) for _ in range(iterations)]
        with mp.Pool(os.cpu_count()) as pool:
            nmls = pool.starmap(_mp_estimate_stochastic_complexity, args)

        # To do monte carlo integration on the log'ed nmls,
        # we need to push the average's (1/N) inside the logsumexp.
        # This should do that.
        # Note: The following line gives the same result, which should
        # verify the correctness of what follows.
        # print(np.log(np.mean([np.exp(n) for n in nmls])))

        #N = len(self.data)
        #nmls = [nml + np.log(1/N) for nml in nmls]
        #comp_n = reduce(np.logaddexp, nmls)
        comp_n = np.log(reduce(add, nmls))
        return comp_n

    def stochastic_complexities(self, families, n=None, iterations=1):
        return {
            family:
            self.stochastic_complexity(family, n=n, iterations=iterations)
            for family in families
        }

    def __repr__(self):
        cls_name = self.__class__.__name__
        num_points = len(self.data)
        a, b = self.sample_space
        return (f"{cls_name}({num_points} points in ({a:.3f}, {b:.3f}), "
                f"base = {self.base})")

    def mdl(self, families):
        relative_entropies = self.relative_entropies(families)
        stochastic_complexities = self.stochastic_complexities(families)
        mdls = []
        for family in families:
            mdl = dict(
                family = family,
                ld = relative_entropies[family],
                lh = stochastic_complexities[family],
            )
            mdl['total'] = mdl['ld'] + mdl['lh']
            #mdl['total'] = mdl['ld']
            mdls.append(mdl)
        #mdls = sorted(mdls, key = lambda d: d['total'], reverse=True)
        #mdls = sorted(mdls, key = lambda d: d['total'])
        mdls = sorted(mdls, key = lambda d: d['ld'], reverse=True)
        return mdls

    def infer_shape(self, families):
        """
            The one thing this is missing is the stochastic
            complexity of each of the given distribution families,
            computed over the standard interval of the observed data.
        """
        #rel_ents = self.relative_entropies(families)
        mdls = self.mdl(families)
        #mdls = sorted(mdl, key=lambda d: d['total'], reverse=True)
        return mdls[0]['family']


if __name__ == '__main__':

    weber = 1

    families = ('norm', 'uniform', 'laplace', 'gamma')

    xs = np.random.laplace(loc=9.0, scale=6.0, size=100)
    obs = Observations(xs, weber = weber)
    print(obs.infer_shape(families))
    mdls = obs.mdl(families)
    for mdl in mdls: print(mdl)

    xs = np.random.uniform(6.0, 12.0, size=100)
    obs = Observations(xs, weber = weber)
    print(obs.infer_shape(families))
    mdls = obs.mdl(families)
    for mdl in mdls: print(mdl)

    xs = np.random.gamma(1.0, 1.0, size=100)
    obs = Observations(xs, weber = weber)
    print(obs.infer_shape(families))
    mdls = obs.mdl(families)
    for mdl in mdls: print(mdl)

    xs = np.random.normal(loc=3.0, scale=0.2, size=100)
    obs = Observations(xs, weber = weber)
    print(obs.infer_shape(families))
    mdls = obs.mdl(families)
    for mdl in mdls: print(mdl)

    #relative_entropies = obs.relative_entropies(families)
    #stochastic_complexities = obs.stochastic_complexities(families)
    #mdls = obs.mdl(families)
    #for mdl in mdls: print(mdl)

    # Plot a Histogram of the Data
    #plt.hist(xs, bins=100)
    #plt.xlim(*obs.sample_space)

    # Plot the Weber Representation
    #xs = np.linspace(-10.0, +10.0, 1000)
    #ys = [obs.represent(x) for x in xs]
    #plt.plot(xs, ys)

    #xs = np.random.uniform(3.0, 6.0, size=1000)
    #obs = Observations(xs, weber = 1)

