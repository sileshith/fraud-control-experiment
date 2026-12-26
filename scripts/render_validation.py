"""Render a completed fixed-look synthetic run, not a deployment readout."""
import argparse
import hashlib
import json
from pathlib import Path
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

def flatten(records):
    result = []
    for r in records:
        x = {k: r.get(k) for k in ('scenario', 'method', 'requested', 'valid', 'failures', 'status',
             'bias', 'bias_mcse', 'variance', 'sd', 'rmse', 'mean_se', 'mean_width')}
        for name in ('coverage', 'rejection'):
            d = r.get(name) or {}
            for k in ('k', 'n', 'rate', 'mcse'):
                x[name + '_' + k] = d.get(k)
            ci = d.get('ci') or [None, None]
            x[name + '_low'], x[name + '_high'] = ci
        result.append(x)
    return pd.DataFrame(result)

def plot(df, out, label):
    names = list(dict.fromkeys(df.scenario))
    fig, axes = plt.subplots(1, 3, figsize=(15, max(6, len(names)*0.55)), sharey=True)
    styles = [('welch', '#23649b', -0.14), ('cuped', '#c65a32', 0.14)]
    for method, color, offset in styles:
        axes[0].plot([], [], 'o', color=color, label=method.upper())
        for i, name in enumerate(names):
            part = df[(df.scenario == name) & (df.method == method)]
            if part.empty:
                continue
            r = part.iloc[0]
            y = i + offset
            if pd.notna(r.bias) and pd.notna(r.bias_mcse):
                axes[0].errorbar(r.bias, y, xerr=1.96*r.bias_mcse, fmt='o', color=color, capsize=2)
            for ax, metric in zip(axes[1:], ('coverage', 'rejection')):
                value, low, high = r[metric+'_rate'], r[metric+'_low'], r[metric+'_high']
                if all(pd.notna(v) for v in (value, low, high)):
                    ax.errorbar(value, y, xerr=[[value-low], [high-value]], fmt='o', color=color, capsize=2)
    axes[0].set_yticks(range(len(names)), names)
    axes[0].invert_yaxis()
    axes[0].axvline(0, color='0.5', lw=0.8, ls='--')
    axes[1].axvline(0.95, color='0.5', lw=0.8, ls='--')
    for ax in axes:
        ax.grid(axis='x', alpha=0.2)
    axes[1].set_xlim(0, 1)
    axes[2].set_xlim(0, 1)
    axes[0].set_xlabel('Bias (bars: ±1.96 MCSE)')
    axes[1].set_xlabel('95% interval coverage')
    axes[2].set_xlabel('Fixed-look rejection rate')
    axes[0].legend(loc='upper center', bbox_to_anchor=(0.5, 1.18), ncol=2, frameon=False)
    fig.suptitle(label + ' — synthetic fixed-look validation', fontsize=14, weight='bold')
    fig.text(0.5, 0.02, 'Rate bars: exact 95% Monte Carlo intervals; missing points may indicate failures', ha='center', fontsize=9)
    fig.tight_layout(rect=(0, 0.04, 1, 0.90))
    fig.savefig(out / 'validation.png', dpi=200)
    fig.savefig(out / 'validation.pdf')
    plt.close(fig)

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('run_dir', type=Path)
    parser.add_argument('output_dir', type=Path)
    args = parser.parse_args()
    state_path = args.run_dir / 'run_state.json'
    summary_path = args.run_dir / 'summary.json'
    state = json.loads(state_path.read_text())
    if state.get('status') != 'COMPLETE':
        raise ValueError('Run is not complete; do not render partial results')
    records = json.loads(summary_path.read_text())
    if not isinstance(records, list) or not records:
        raise ValueError('Empty or malformed summary')
    df = flatten(records)
    args.output_dir.mkdir(parents=True, exist_ok=False)
    df.to_csv(args.output_dir / 'summary.csv', index=False)
    label = args.run_dir.name + ' (' + str(state.get('mode', 'unknown')) + ') R=' + str(df.requested.iloc[0])
    plot(df, args.output_dir, label)
    hashes = {p.name: hashlib.sha256(p.read_bytes()).hexdigest() for p in (state_path, summary_path)}
    manifest = {'source_run': str(args.run_dir), 'mode': state.get('mode'), 'source_sha256': hashes, 'decision_allowed': False}
    (args.output_dir / 'manifest.json').write_text(json.dumps(manifest, indent=2) + '\n')
    print('Synthetic validation only:', args.output_dir)

if __name__ == '__main__':
    main()
