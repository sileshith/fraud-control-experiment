"""Fixed-look synthetic Monte Carlo; never a decision engine."""
import argparse
import csv
import hashlib
import json
import platform
import subprocess
import time
from pathlib import Path

import numpy as np
import pandas as pd
import scipy
from scipy.stats import binomtest
from estimators import welch, cuped
from simulate import generate, load_config

SCENARIOS = {
    'null': {'relative_loss_reduction': 0.0},
    'below': {'relative_loss_reduction': 0.1},
    'mde': {},
    'above': {'relative_loss_reduction': 0.3},
    'weak-x': {'pre_count_low': 20.0, 'pre_count_high': 20.0},
    'strong-x': {'pre_count_low': 5.0, 'pre_count_high': 55.0},
    'sparse': {'fraud_probability_low': 0.01, 'fraud_probability_high': 0.0333333333333333},
    'less-sparse': {'fraud_probability_low': 0.04, 'fraud_probability_high': 0.1333333333333333},
    'heavy-tail': {'loss_cv': 2.5},
    'half-n': {'max_n': 37605},
    'double-n': {'max_n': 150420},
}
FIELDS = ['scenario', 'rep', 'n', 'method', 'status', 'error', 'truth', 'cohort_truth', 'estimate', 'se', 'p', 'ci_lo', 'ci_hi', 'theta']

def population_truth(c):
    p = (1 - c['high_risk_share']) * c['fraud_probability_low'] + c['high_risk_share'] * c['fraud_probability_high']
    return -c['relative_loss_reduction'] * c['loss_mean'] * p

def one(c, scenario, rep):
    n = c['max_n']
    base = dict(scenario=scenario, rep=rep, n=n, truth=population_truth(c))
    try:
        observed, paired = generate(c, n, rep)
        base['cohort_truth'] = float((paired.loss1 - paired.loss0).mean())
    except Exception as exc:
        return [dict(base, method=m, status='ERROR', error=repr(exc)) for m in ('welch', 'cuped')]
    y = observed.loss.to_numpy()
    x = observed.pre_count.to_numpy()
    w = observed.assignment.to_numpy()
    rows = []
    for name, fn, args in [('welch', welch, (y, w)), ('cuped', cuped, (y, x, w))]:
        row = dict(base, method=name)
        try:
            result = fn(*args)
            vals = [result['delta'], result['se'], result['p'], *result['ci']]
            if not np.isfinite(vals).all():
                raise ValueError('non-finite estimate or interval')
            row.update(status='OK', estimate=vals[0], se=vals[1], p=vals[2], ci_lo=vals[3], ci_hi=vals[4], theta=result.get('theta', ''))
        except Exception as exc:
            row.update(status='ERROR', error=repr(exc))
        rows.append(row)
    return rows

def proportion(flags):
    n = len(flags)
    k = int(np.sum(flags))
    p = k / n
    ci = binomtest(k, n).proportion_ci(confidence_level=0.95, method='exact')
    return dict(k=k, n=n, rate=p, mcse=float(np.sqrt(p * (1 - p) / n)), ci=[float(ci.low), float(ci.high)])

def summarize(rows, requested):
    summaries = []
    for scenario in SCENARIOS:
        subset = [r for r in rows if r['scenario'] == scenario]
        for method in ('welch', 'cuped'):
            group = [r for r in subset if r['method'] == method]
            ok = [r for r in group if r['status'] == 'OK']
            s = dict(scenario=scenario, method=method, requested=requested, valid=len(ok), failures=len(group)-len(ok), status='COMPLETE' if len(ok)==requested else 'INCOMPLETE')
            if len(ok) >= 2:
                est = np.array([r['estimate'] for r in ok])
                truth = np.array([r['truth'] for r in ok])
                err = est - truth
                var = float(np.var(est, ddof=1))
                covered = [r['ci_lo'] <= r['truth'] <= r['ci_hi'] for r in ok]
                rejected = [r['p'] < 0.05 for r in ok]
                s.update(bias=float(err.mean()), bias_mcse=float(np.std(err, ddof=1)/np.sqrt(len(ok))), variance=var, sd=float(np.sqrt(var)), rmse=float(np.sqrt(np.mean(err**2))))
                s.update(mean_se=float(np.mean([r['se'] for r in ok])), mean_width=float(np.mean([r['ci_hi']-r['ci_lo'] for r in ok])), coverage=proportion(covered), rejection=proportion(rejected))
            summaries.append(s)
        a = {r['rep']: r['estimate'] for r in subset if r['method']=='welch' and r['status']=='OK'}
        b = {r['rep']: r['estimate'] for r in subset if r['method']=='cuped' and r['status']=='OK'}
        ids = sorted(a.keys() & b.keys())
        reduction = None
        if len(ids) >= 2:
            va = np.var([a[i] for i in ids], ddof=1)
            if va > 0:
                reduction = float(1 - np.var([b[i] for i in ids], ddof=1) / va)
        summaries.append(dict(scenario=scenario, method='paired_variance_reduction', paired_n=len(ids), value=reduction))
    return summaries

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--mode', required=True, choices=['pilot', 'principal'])
    ap.add_argument('--out-dir', required=True)
    args = ap.parse_args()
    paths = ['config/simulation.json', 'docs/simulation_protocol.md', 'scripts/simulate.py', 'scripts/estimators.py', 'scripts/validate_fixed_look.py']
    state = subprocess.check_output(['git', 'status', '--porcelain', '--', *paths], text=True)
    if args.mode == 'principal' and state.strip():
        raise RuntimeError('Commit all protocol, config and code paths before principal run')
    commit = subprocess.check_output(['git', 'rev-parse', 'HEAD'], text=True).strip()
    hashes = {p: hashlib.sha256(Path(p).read_bytes()).hexdigest() for p in paths}
    config, config_hash = load_config('config/simulation.json')
    reps = 3 if args.mode == 'pilot' else 1000
    out = Path(args.out_dir)
    out.mkdir(parents=True, exist_ok=False)
    start = time.time()
    rows = []
    completed = []
    state_path = out / 'run_state.json'
    state_path.write_text(json.dumps(dict(status='IN_PROGRESS', mode=args.mode, commit=commit, hashes=hashes, completed=completed), indent=2))
    for scenario, overrides in SCENARIOS.items():
        c = dict(config)
        c.update(overrides)
        for rep in range(reps):
            rows.extend(one(c, scenario, rep))
            if (rep + 1) % 25 == 0:
                pd.DataFrame(rows, columns=FIELDS).to_csv(out / 'checkpoint.csv', index=False)
        completed.append(scenario)
        pd.DataFrame(rows, columns=FIELDS).to_csv(out / 'checkpoint.csv', index=False)
        state_path.write_text(json.dumps(dict(status='IN_PROGRESS', mode=args.mode, commit=commit, hashes=hashes, completed=completed), indent=2))
        print(scenario, 'finished', flush=True)
    with (out / 'replicates.csv').open('w', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=FIELDS)
        writer.writeheader()
        writer.writerows(rows)
    summary = summarize(rows, reps)
    (out / 'summary.json').write_text(json.dumps(summary, indent=2, allow_nan=False) + '\n')
    meta = dict(mode=args.mode, requested_per_scenario=reps, config_sha256=config_hash,
                git_commit=commit, dirty_paths=state.strip(), hashes=hashes,
                python=platform.python_version(), numpy=np.__version__, pandas=pd.__version__,
                scipy=scipy.__version__, elapsed_seconds=time.time()-start,
                scenarios=SCENARIOS, decision_allowed=False)
    (out / 'metadata.json').write_text(json.dumps(meta, indent=2) + '\n')
    state_path.write_text(json.dumps(dict(status='COMPLETE', mode=args.mode, commit=commit, hashes=hashes, completed=completed), indent=2))
    print('Saved', out, 'mode', args.mode, 'decision_allowed=False')

if __name__ == '__main__':
    main()
