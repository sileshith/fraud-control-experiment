"""Descriptive synthetic aggregate demonstration, not a decision engine."""
import argparse
import hashlib
import io
import json
from pathlib import Path
import pandas as pd
from simulate import load_config
from qa import check
from estimators import welch, cuped, bootstrap, completion_guardrail, revenue_guardrail

def analyze(df, config, expected_n):
    qa = check(df, config, expected_n)
    report = {'scope': 'synthetic aggregate demonstration only', 'decision_allowed': False, 'qa': qa}
    if qa['status'] != 'PASS':
        report['status'] = 'BLOCKED'
        return report
    try:
        y, x, w = df.loss.to_numpy(), df.pre_count.to_numpy(), df.assignment.to_numpy()
        base, adj = welch(y, w), cuped(y, x, w)
        relative = base['delta'] / base['mean_c'] if base['mean_c'] > 0 else None
        ci_boot = bootstrap(y, x, w, config['bootstrap_replicates'], config['bootstrap_seed'])
        g1 = completion_guardrail(df.completed, df.attempts, w)
        g2 = revenue_guardrail(df.revenue, w)
    except (ValueError, FloatingPointError) as exc:
        report.update(status='BLOCKED', error=str(exc))
        return report
    report.update(status='DESCRIPTIVE', units='loss per enrolled customer', baseline=base, cuped=adj, relative_loss_change=relative, bootstrap_cuped_ci=ci_boot, estimated_se_variance_reduction=1-(adj['se']/base['se'])**2, completion=g1, revenue=g2)
    report['notice'] = 'Fixed-look intervals only. Not sequentially adjusted. A/A, power and real-event QA are not validated; no ship/hold decision.'
    return report

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--input', required=True)
    ap.add_argument('--expected-n', type=int, required=True)
    ap.add_argument('--config', default='config/simulation.json')
    ap.add_argument('--json', required=True)
    ap.add_argument('--summary', required=True)
    args = ap.parse_args()
    out, summary = Path(args.json), Path(args.summary)
    if out.resolve() == summary.resolve():
        raise ValueError('output paths must differ')
    try:
        config, digest = load_config(args.config)
        raw = Path(args.input).read_bytes()
        df = pd.read_csv(io.BytesIO(raw), dtype={'customer_id': str})
        report = analyze(df, config, args.expected_n)
        report.update(config_sha256=digest, input_sha256=hashlib.sha256(raw).hexdigest())
    except Exception as exc:
        report = dict(status='BLOCKED', decision_allowed=False, scope='synthetic aggregate demonstration only', error=str(exc))
    encoded = json.dumps(report, indent=2, allow_nan=False)
    for path in (out, summary):
        path.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(encoded + '\n')
    summary.write_text('# Synthetic demonstration — not a decision\n\n```json\n' + encoded + '\n```\n')
    print('Status:', report['status'], '; decision allowed: false')
    if report['status'] == 'BLOCKED':
        raise SystemExit(1)

if __name__ == '__main__':
    main()
