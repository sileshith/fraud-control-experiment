"""Render a compact synthetic fixed-look rejection summary from retained data."""
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
root = Path(__file__).resolve().parents[1]
d = pd.read_csv(root / 'figures/validation/summary.csv', keep_default_na=False, na_values=[''])
fig, ax = plt.subplots(figsize=(8, 4.5))
for method, offset, color in [('welch', -0.09, '#264653'), ('cuped', 0.09, '#e76f51')]:
    sub = d[(d.scenario.isin(['null', 'mde'])) & (d.method == method)].set_index('scenario').loc[['null', 'mde']]
    assert (sub.valid == 1000).all() and (sub.failures == 0).all()
    y = 100 * sub.rejection_rate.to_numpy()
    lo = 100 * sub.rejection_low.to_numpy()
    hi = 100 * sub.rejection_high.to_numpy()
    ax.errorbar([offset, 1 + offset], y, yerr=[y-lo, hi-y], fmt='o', color=color, capsize=5, markersize=8, linewidth=2, label=method.upper())
ax.set_xticks([0, 1], ['Null', 'MDE'])
ax.set_xlim(-0.45, 1.45)
ax.set_ylim(0, 100)
ax.set_ylabel('Rejection rate (%)')
ax.set_title('Synthetic fixed-look rejection | 1,000 replicates')
ax.grid(axis='y', alpha=.25)
ax.legend(loc='center', frameon=True)
fig.text(.5, .01, 'Bars: Monte Carlo 95% intervals • Simplified DGP; not the sequential gate', ha='center', fontsize=10)
fig.tight_layout(rect=(0, .04, 1, 1))
fig.savefig(root / 'figures/validation/deck_rejection.png', dpi=180, bbox_inches='tight')
