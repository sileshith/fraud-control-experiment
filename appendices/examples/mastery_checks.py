"""Eight deterministic synthetic educational checks, not primary trial validation.

Run: python appendices/examples/mastery_checks.py
"""
from statistics import NormalDist
import math
import numpy as np


def ols_fwl_demo():
    rng = np.random.default_rng(20261226)
    n = 600
    x = rng.normal(size=n)
    d = (rng.uniform(size=n) < .5).astype(float)
    y = 2. + .8*d + 1.5*x + rng.normal(scale=.5, size=n)
    w = np.column_stack((np.ones(n), x))
    full = np.column_stack((w, d))
    full_coef = np.linalg.lstsq(full, y, rcond=None)[0][-1]
    ry = y - w @ np.linalg.lstsq(w, y, rcond=None)[0]
    rd = d - w @ np.linalg.lstsq(w, d, rcond=None)[0]
    partial = rd @ ry / (rd @ rd)
    assert np.isclose(full_coef, partial, atol=1e-12)
    return float(full_coef)


def cuped_demo():
    rng = np.random.default_rng(18)
    n = 4000
    pre = rng.normal(size=n)
    d = np.r_[np.zeros(n//2), np.ones(n//2)]
    y = 3 + .5*d + 2*pre + rng.normal(size=n)
    theta = np.cov(pre, y, ddof=1)[0, 1] / np.var(pre, ddof=1)
    adj = y-theta*(pre-pre.mean())
    delta = adj[d == 1].mean()-adj[d == 0].mean()
    assert np.isfinite(delta) and np.var(adj) < np.var(y)
    return float(theta), float(delta)


def ratio_delta_demo():
    rng = np.random.default_rng(24)
    x = rng.integers(1, 5, size=600)
    y = 5*x+rng.normal(scale=2, size=len(x))
    r = y.mean()/x.mean()
    se2 = np.var(y-r*x, ddof=1)/(len(x)*x.mean()**2)
    assert math.isclose(r, y.sum()/x.sum(), rel_tol=1e-12) and se2 > 0
    return float(r), float(math.sqrt(se2))


def sample_size_demo(sigma=2.0, delta=.5, alpha=.05, power=.8):
    assert sigma > 0 and delta > 0 and 0 < alpha < 1 and 0 < power < 1
    z = NormalDist().inv_cdf
    return math.ceil(2*((z(1-alpha/2)+z(power))*sigma/delta)**2)


def mcse_demo():
    k, n = 48, 1000
    p = k/n
    mcse = math.sqrt(p*(1-p)/n)
    assert round(p*100, 2) == 4.8 and .0067 < mcse < .0069
    return p, mcse


def propensity_aipw_demo():
    # Known nuisance functions: a teaching identity, not fitted AIPW validation.
    rng = np.random.default_rng(2026)
    n = 15000
    x = rng.uniform(-1, 1, size=n)
    e = .5+.2*x
    d = (rng.uniform(size=n) < e).astype(float)
    m0 = 1+.4*x
    m1 = m0-.75
    y = m0+d*(m1-m0)+rng.normal(scale=.5, size=n)
    score = (m1-m0)+d*(y-m1)/e-(1-d)*(y-m0)/(1-e)
    ate = float(score.mean())
    assert abs(ate+.75) < .03
    return ate


def dml_partial_linear_demo():
    rng = np.random.default_rng(709)
    n = 1600
    x = rng.normal(size=n)
    d = .8*x+rng.normal(size=n)
    truth = -.6
    y = truth*d+1.3*x+rng.normal(size=n)
    yh, dh = np.zeros(n), np.zeros(n)
    folds = np.array_split(rng.permutation(n), 2)
    for held in folds:
        train = np.setdiff1d(np.arange(n), held, assume_unique=True)
        wtrain = np.column_stack((np.ones(len(train)), x[train]))
        wheld = np.column_stack((np.ones(len(held)), x[held]))
        yh[held] = wheld @ np.linalg.lstsq(wtrain, y[train], rcond=None)[0]
        dh[held] = wheld @ np.linalg.lstsq(wtrain, d[train], rcond=None)[0]
    yr, dr = y-yh, d-dh
    theta = float((dr @ yr)/(dr @ dr))
    assert abs(theta-truth) < .11
    return theta


def multiplicity_demo():
    p = np.array([.003, .012, .041, .30])
    m = len(p)
    order = np.argsort(p)
    holm = np.zeros(m, dtype=bool)
    for rank, idx in enumerate(order):
        if p[idx] > .05/(m-rank):
            break
        holm[idx] = True
    q = .05
    passing = np.where(p[order] <= q*np.arange(1, m+1)/m)[0]
    bh = np.zeros(m, dtype=bool)
    if passing.size:
        bh[order[:passing[-1]+1]] = True
    assert holm.tolist() == [True, True, False, False]
    assert bh.tolist() == [True, True, False, False]
    return holm.tolist(), bh.tolist()


def main():
    checks = {
        "FWL coefficient": ols_fwl_demo(),
        "CUPED theta and adjusted delta": cuped_demo(),
        "Ratio estimate and delta SE": ratio_delta_demo(),
        "Two-arm n per arm": sample_size_demo(),
        "A/A crossing rate and MCSE": mcse_demo(),
        "AIPW known-nuisance synthetic ATE": propensity_aipw_demo(),
        "DML partially linear coefficient": dml_partial_linear_demo(),
        "Holm and BH rejections": multiplicity_demo(),
    }
    for name, value in checks.items():
        print(f"{name}: {value}")
    print("PASS: eight deterministic educational checks, not primary experiment validation")


if __name__ == "__main__":
    main()
