"""Synthetic sequential surrogate, never a production decision engine."""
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
from scipy.stats import chisquare, binomtest
from simulate import generate, load_config
from estimators import cuped, completion_guardrail, revenue_guardrail

def classify(z, boundary, g1, g2, look):
    if z <= -boundary and g1['meets_margin'] and g2['meets_margin']:
        return 'SHIP'
    if look < 3 and g1['delta'] < -0.02 and g1['se'] > 0 and abs(g1['delta']/g1['se']) >= 3:
        return 'HARM'
    if look == 3:
        return 'INVESTIGATE' if z >= boundary else 'HOLD'
    return None

def one(c, scenario, rep):
    rows = []
    result = dict(scenario=scenario, rep=rep, status='ERROR', decision='', stop_look=None, any_cross=False, error='')
    try:
        observed, _ = generate(c, c['max_n'], rep)
        decision = None
        for look, (n, boundary) in enumerate(zip(c['looks'], c['boundaries']), 1):
            a = observed.iloc[:n]
            w = a.assignment.to_numpy()
            p = float(chisquare([int((w == 0).sum()), int((w == 1).sum())]).pvalue)
            row = dict(scenario=scenario, rep=rep, look=look, n=n, boundary=boundary, srm_p=p, after_stop=decision is not None)
            rows.append(row)
            if p < 0.001:
                result.update(status='SRM_INVALID', error=f'SRM at look {look}', decision='INVALID', stop_look=look)
                return rows, result
            fit = cuped(a.loss.to_numpy(), a.pre_count.to_numpy(), w)
            g1 = completion_guardrail(a.completed.to_numpy(), a.attempts.to_numpy(), w)
            g2 = revenue_guardrail(a.revenue.to_numpy(), w)
            z = fit['delta'] / fit['se']
            if not np.isfinite([z, g1['delta'], g1['se'], g2['relative'], g2['se']]).all(): raise ValueError('non-finite statistic')
            row.update(z=z, delta=fit['delta'], se=fit['se'], theta=fit['theta'],
                       g1_delta=g1['delta'], g1_se=g1['se'], g1_low=g1['ci'][0], g1_pass=g1['meets_margin'],
                       g2_relative=g2['relative'], g2_se=g2['se'], g2_low=g2['ci'][0], g2_pass=g2['meets_margin'])
            result['any_cross'] = result['any_cross'] or abs(z) >= boundary
            if decision is None:
                decision = classify(z, boundary, g1, g2, look)
                if decision is not None:
                    result.update(decision=decision, stop_look=look)
                    break
        result['status'] = 'OK'
    except Exception as exc:
        result['error'] = repr(exc)
    return rows, result

def rate(flags):
    n, k = len(flags), int(sum(flags))
    if not n:
        return None
    p = k / n
    ci = binomtest(k, n).proportion_ci(confidence_level=0.95, method='exact')
    return dict(k=k, n=n, rate=p, mcse=float(np.sqrt(p*(1-p)/n)), ci=[float(ci.low), float(ci.high)])

def report(results, requested):
    out = {}
    for scenario in ('AA', 'MDE', 'HARM'):
        cases = [r for r in results if r['scenario'] == scenario]
        ok = [r for r in cases if r['status'] == 'OK']
        complete = len(cases) == requested and all(r['status'] in ('OK', 'SRM_INVALID') for r in cases)
        out[scenario] = dict(requested=requested, completed=len(cases), valid=len(ok),
                             invalid=sum(r['status']=='SRM_INVALID' for r in cases), errors=sum(r['status']=='ERROR' for r in cases),
                             any_cross=rate([r['any_cross'] for r in cases]) if complete else None,
                             ship=rate([r['decision'] == 'SHIP' for r in cases]) if complete else None,
                             harm=rate([r['decision'] == 'HARM' for r in cases]) if complete else None,
            conditional_valid_ship=rate([r['decision'] == 'SHIP' for r in ok]),
                             status='COMPLETE' if complete else 'INCOMPLETE')
    return out

def checkpoint(out, rows, results, meta, requested, state):
    pd.DataFrame(rows).to_csv(out / 'looks.csv', index=False)
    pd.DataFrame(results).to_csv(out / 'replicates.csv', index=False)
    (out / 'summary.json').write_text(json.dumps(report(results, requested), indent=2, allow_nan=False) + '\n')
    (out / 'run_state.json').write_text(json.dumps(dict(meta=meta, state=state, completed=len(results)), indent=2) + '\n')

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--out', required=True)
    parser.add_argument('--pilot', action='store_true')
    args = parser.parse_args()
    tracked = ['config/simulation.json', 'scripts/simulate.py', 'scripts/estimators.py',
               'scripts/validate_stop_followup.py', 'docs/sequential_stop_followup_protocol.md']
    dirty = subprocess.check_output(['git', 'status', '--porcelain', '--'] + tracked, text=True)
    if dirty and not args.pilot:
        raise RuntimeError('Commit all sequential inputs before principal run: ' + dirty)
    head = subprocess.check_output(['git', 'rev-parse', 'HEAD'], text=True).strip()
    hashes = {p: hashlib.sha256(Path(p).read_bytes()).hexdigest() for p in tracked}
    meta = dict(head=head, hashes=hashes, pilot=args.pilot, python=platform.python_version(),
                numpy=np.__version__, pandas=pd.__version__, scipy=scipy.__version__,
                start_unix=time.time(), scope='synthetic surrogate only; never a deployment decision')
    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=False)
    config, _ = load_config('config/simulation.json')
    count, start = (3, 9000) if args.pilot else (1000, 3000)
    rows, results = [], []
    checkpoint(out, rows, results, meta, count, 'IN_PROGRESS')
    for scenario in ('AA', 'MDE', 'HARM'):
        c = dict(config)
        if scenario == 'AA':
            c['relative_loss_reduction'] = 0.0
            c['completion_treatment'] = c['completion_control']
        elif scenario == 'HARM':
            c['completion_treatment'] = c['completion_control'] - 0.05
        for rep in range(start, start + count):
            look_rows, result = one(c, scenario, rep)
            rows.extend(look_rows)
            results.append(result)
            if len(results) % 25 == 0:
                checkpoint(out, rows, results, meta, count, 'IN_PROGRESS')
    meta['end_unix'] = time.time()
    state = 'COMPLETE' if all(r['status'] in ('OK', 'SRM_INVALID') for r in results) else 'COMPLETE_WITH_ERRORS'
    checkpoint(out, rows, results, meta, count, state)
    print(json.dumps(report(results, count), indent=2))

if __name__ == '__main__':
    main()
