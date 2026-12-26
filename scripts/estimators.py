"""Experimental fixed-look estimators; not a validated decision system."""
import numpy as np
from scipy.stats import norm, t

def _split(y, assignment):
    y = np.asarray(y, dtype=float)
    w = np.asarray(assignment)
    if y.ndim != 1 or w.shape != y.shape or not np.isfinite(y).all() or not np.isin(w, [0, 1]).all():
        raise ValueError('invalid input')
    a, b = y[w == 1], y[w == 0]
    if min(len(a), len(b)) < 2:
        raise ValueError('at least two customers per arm required')
    return a, b

def welch(y, assignment):
    a, b = _split(y, assignment)
    v1, v0 = a.var(ddof=1) / len(a), b.var(ddof=1) / len(b)
    se2 = v1 + v0
    if se2 <= 0:
        raise ValueError('undefined Welch standard error')
    df = se2**2 / (v1**2 / (len(a)-1) + v0**2 / (len(b)-1))
    delta, se = a.mean() - b.mean(), np.sqrt(se2)
    critical = t.ppf(0.975, df)
    return dict(n_t=len(a), n_c=len(b), mean_t=float(a.mean()), mean_c=float(b.mean()), delta=float(delta), se=float(se), df=float(df), p=float(2*t.sf(abs(delta/se), df)), ci=[float(delta-critical*se), float(delta+critical*se)])

def cuped(y, x, assignment):
    y, x = np.asarray(y, dtype=float), np.asarray(x, dtype=float)
    _split(y, assignment)
    if x.shape != y.shape or not np.isfinite(x).all() or x.var(ddof=1) <= 0:
        raise ValueError('invalid or constant preperiod covariate')
    theta = np.cov(x, y, ddof=1)[0, 1] / x.var(ddof=1)
    adjusted = y - theta * (x - x.mean())
    result = welch(adjusted, assignment)
    result['theta'] = float(theta)
    return result

def bootstrap(y, x, assignment, repetitions, seed):
    y, x, w = np.asarray(y, float), np.asarray(x, float), np.asarray(assignment)
    _split(y, w)
    if repetitions < 2:
        raise ValueError('at least two replicates required')
    rng = np.random.default_rng(seed)
    i1, i0 = np.flatnonzero(w == 1), np.flatnonzero(w == 0)
    estimates = []
    for _ in range(repetitions):
        idx = np.concatenate([rng.choice(i1, len(i1), replace=True), rng.choice(i0, len(i0), replace=True)])
        xx, yy, ww = x[idx], y[idx], w[idx]
        if xx.var(ddof=1) <= 0:
            raise ValueError('degenerate bootstrap covariate')
        theta = np.cov(xx, yy, ddof=1)[0, 1] / xx.var(ddof=1)
        adjusted = yy - theta * (xx - xx.mean())
        estimates.append(float(adjusted[ww == 1].mean() - adjusted[ww == 0].mean()))
    return [float(z) for z in np.quantile(estimates, [0.025, 0.975])]

def completion_guardrail(completed, attempts, assignment):
    c1, c0 = _split(completed, assignment)
    a1, a0 = _split(attempts, assignment)
    if any((c < 0).any() or (a < c).any() or a.sum() <= 0 for c, a in [(c1, a1), (c0, a0)]):
        raise ValueError('invalid completion denominator')
    r1, r0 = c1.sum()/a1.sum(), c0.sum()/a0.sum()
    v1 = ((c1-r1*a1)/a1.mean()).var(ddof=1)/len(a1)
    v0 = ((c0-r0*a0)/a0.mean()).var(ddof=1)/len(a0)
    delta, se = r1-r0, np.sqrt(v1+v0)
    q = norm.ppf(0.975)
    return dict(rate_t=float(r1), rate_c=float(r0), delta=float(delta), se=float(se), ci=[float(delta-q*se), float(delta+q*se)], margin=-0.02, meets_margin=bool(delta-q*se > -0.02))

def revenue_guardrail(revenue, assignment):
    a, b = _split(revenue, assignment)
    if (a < 0).any() or (b < 0).any() or b.mean() <= 0:
        raise ValueError('invalid revenue or zero control mean')
    m1, m0 = a.mean(), b.mean()
    relative = m1/m0 - 1
    se = np.sqrt(a.var(ddof=1)/(len(a)*m0**2) + m1**2*b.var(ddof=1)/(len(b)*m0**4))
    q = norm.ppf(0.975)
    return dict(mean_t=float(m1), mean_c=float(m0), relative=float(relative), se=float(se), ci=[float(relative-q*se), float(relative+q*se)], margin=-0.02, meets_margin=bool(relative-q*se > -0.02))
