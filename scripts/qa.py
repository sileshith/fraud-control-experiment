"""Synthetic aggregate QA. Not a substitute for independent event/roster checks."""
import argparse
import hashlib
import json
from pathlib import Path
import numpy as np
import pandas as pd
from scipy.stats import binomtest
from simulate import load_config

REQUIRED = {'customer_id', 'assignment', 'pre_count', 'attempts', 'completed', 'revenue', 'loss'}

def check(df, config, expected_n):
    errors, warnings, metrics = [], [], {'n': int(len(df))}
    if set(df.columns) != REQUIRED or not df.columns.is_unique:
        errors.append('schema mismatch or duplicate columns; no truth or unapproved covariates allowed')
        return {'status': 'FAIL', 'errors': errors, 'warnings': warnings, 'metrics': metrics}
    if expected_n <= 0 or len(df) != expected_n:
        errors.append('enrolled count differs from expected count')
    ids = df['customer_id']
    if ids.isna().any() or (ids.astype(str).str.len() == 0).any() or ids.duplicated().any():
        errors.append('missing or duplicate customer identifiers')
    x = df.drop(columns='customer_id').apply(pd.to_numeric, errors='coerce')
    if not np.isfinite(x.to_numpy(dtype=float)).all():
        errors.append('missing, nonnumeric, or nonfinite values')
        return {'status': 'FAIL', 'errors': errors, 'warnings': warnings, 'metrics': metrics}
    if not x['assignment'].isin([0, 1]).all():
        errors.append('invalid assignment')
    for col in ['pre_count', 'attempts', 'completed']:
        if (x[col] < 0).any() or (x[col] % 1 != 0).any():
            errors.append(col + ' must be a nonnegative integer')
    if (x['attempts'] < 1).any() or (x['completed'] > x['attempts']).any():
        errors.append('invalid attempt/completion counts')
    if (x[['loss', 'revenue']] < 0).any().any():
        errors.append('negative loss or revenue')
    if not ids.isna().any() and x['assignment'].isin([0, 1]).all():
        expected = ids.astype(str).map(lambda k: int.from_bytes(hashlib.sha256((config['salt'] + k).encode()).digest(), 'big') % 1000 < 500).astype(int)
        if not np.array_equal(expected.to_numpy(), x['assignment'].to_numpy()):
            errors.append('assignment does not match salted SHA allocation')
    if x['assignment'].isin([0, 1]).all() and len(df) > 0:
        n1 = int(x['assignment'].sum())
        metrics.update({'treatment_n': n1, 'control_n': len(df) - n1, 'srm_p': float(binomtest(n1, len(df), 0.5).pvalue)})
        if n1 == 0 or n1 == len(df) or metrics['srm_p'] < 0.001:
            errors.append('SRM or empty arm')
        else:
            a, b = x.loc[x.assignment == 1, 'pre_count'], x.loc[x.assignment == 0, 'pre_count']
            scale = np.sqrt((a.var(ddof=1) + b.var(ddof=1)) / 2)
            smd = float((a.mean() - b.mean()) / scale) if np.isfinite(scale) and scale > 0 else None
            metrics['pre_count_smd'] = smd
            if smd is None or abs(smd) > 0.1:
                warnings.append('pre-count balance is undefined or |SMD| > 0.1; investigate, not proof of randomization failure')
    status = 'FAIL' if errors else ('WARN' if warnings else 'PASS')
    return {'status': status, 'errors': errors, 'warnings': warnings, 'metrics': metrics}

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--input', required=True)
    ap.add_argument('--expected-n', required=True, type=int)
    ap.add_argument('--config', default='config/simulation.json')
    ap.add_argument('--json', required=True)
    ap.add_argument('--summary', required=True)
    args = ap.parse_args()
    c, digest = load_config(args.config)
    df = pd.read_csv(args.input, dtype={'customer_id': str})
    result = check(df, c, args.expected_n)
    result.update({'scope': 'synthetic aggregate only', 'config_sha256': digest, 'decision_allowed': False})
    result["input_sha256"] = hashlib.sha256(Path(args.input).read_bytes()).hexdigest()
    paths = [Path(args.json), Path(args.summary)]
    for path in paths:
        path.parent.mkdir(parents=True, exist_ok=True)
    paths[0].write_text(json.dumps(result, indent=2, allow_nan=False) + '\n')
    paths[1].write_text('# Synthetic aggregate QA\n\n' + 'Status: ' + result['status'] + '\n\n' + 'Not authorization for a real decision; event and roster checks not implemented.\n\n' + '```json\n' + json.dumps(result, indent=2, allow_nan=False) + '\n```\n')
    print(json.dumps(result, indent=2, allow_nan=False))
    if result['status'] == 'FAIL':
        raise SystemExit(1)

if __name__ == '__main__':
    main()
