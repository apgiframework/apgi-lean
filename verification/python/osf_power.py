"""Power and sample-size formulas for recomputing the power statements of OSF Table 3 (TC-26, round 84).

Exact noncentral-t power by numerical integration over the chi-square variable (mpmath, no scipy), Fisher-z
power and sample size for a correlation, and the one-numerator-df F test as a squared noncentral t with Cohen's
λ = f²·N. These are the textbook designs; which design a Table 3 row uses is the reading recorded beside each
statement in test_admissibility.py, not a claim of the locked record.
"""
from __future__ import annotations

import mpmath as mp

mp.mp.dps = 20


def ncdf(x):
    return (1 + mp.erf(x / mp.sqrt(2))) / 2


def nq(p):
    return mp.findroot(lambda x: ncdf(x) - p, 1)


def tcdf(t, df):
    tail = mp.betainc(mp.mpf(df) / 2, mp.mpf(1) / 2, 0, df / (df + t * t), regularized=True) / 2
    return 1 - tail if t >= 0 else tail


def tq(p, df):
    return mp.findroot(lambda t: tcdf(t, df) - p, 2)


def nct_power(delta, df, alpha) -> float:
    """Two-sided power of a t test with noncentrality delta and df degrees of freedom at level alpha."""
    c = tq(1 - mp.mpf(alpha) / 2, df)
    k = mp.mpf(df) / 2

    def dens(v):
        return mp.exp((k - 1) * mp.log(v) - v / 2 - k * mp.log(2) - mp.loggamma(k))
    up = mp.quad(lambda v: dens(v) * (1 - ncdf(c * mp.sqrt(v / df) - delta)), [0, df, mp.inf])
    lo = mp.quad(lambda v: dens(v) * ncdf(-c * mp.sqrt(v / df) - delta), [0, df, mp.inf])
    return float(up + lo)


def one_sample(d, n, alpha) -> float:
    """One-sample or paired t test, standardized effect d, n participants (pairs)."""
    return nct_power(d * mp.sqrt(n), n - 1, alpha)


def two_sample(d, n_per_group, alpha) -> float:
    """Independent two-sample t test, equal groups of n_per_group."""
    return nct_power(d * mp.sqrt(mp.mpf(n_per_group) / 2), 2 * n_per_group - 2, alpha)


def fisher_n(r, alpha, power) -> float:
    """Fisher-z sample size for a two-tailed test of a correlation r (unrounded)."""
    return float(((nq(1 - mp.mpf(alpha) / 2) + nq(power)) / mp.atanh(r)) ** 2 + 3)


def fisher_power(r, n, alpha) -> float:
    return float(ncdf(mp.atanh(r) * mp.sqrt(n - 3) - nq(1 - mp.mpf(alpha) / 2)))


def f1_power(f2, n, alpha, predictors) -> float:
    """F test of one added predictor (numerator df 1) in a regression with `predictors` predictors in all,
    λ = f²·N: the F statistic is the square of a noncentral t with δ = √λ and df = N − predictors − 1."""
    return nct_power(mp.sqrt(mp.mpf(f2) * n), n - predictors - 1, alpha)
