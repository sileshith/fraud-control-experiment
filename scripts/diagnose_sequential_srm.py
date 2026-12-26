"""Read-only diagnostic of the retained synthetic sequential snapshot."""
import hashlib
import json
import math
from pathlib import Path
import pandas as pd
from scipy.stats import chisquare
from simulate import generate, load_config

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / 'results/sequential_20261226'

def main():
    state = json.loads((DATA / 'run_state.json').read_text())
    for path, expected in state['meta']['hashes'].items():
        actual = hashlib.sha256((ROOT / path).read_bytes()).hexdigest()
        if actual != expected:
            raise RuntimeError(f'Input differs from retained run: {path}')
    config, _ = load_config(ROOT / 'config/simulation.json')
    looks = pd.read_csv(DATA / 'looks.csv')
    reps = pd.read_csv(DATA / 'replicates.csv', dtype={'any_cross': str})
    if len(reps) != state['completed'] or reps.duplicated(['scenario', 'rep']).any():
        raise RuntimeError('Incomplete or duplicate replicate records')
    if set(reps.status) != {'OK', 'SRM_INVALID'}:
        raise RuntimeError('Unexpected replicate status')
    invalid = reps[reps.status == 'SRM_INVALID']
    if state['state'] != 'COMPLETE_WITH_ERRORS' or invalid.empty:
        raise RuntimeError('Unexpected snapshot state')
    print('Synthetic snapshot: checksums matched; original records unchanged.')
    print('scenario rep look n control treatment SRM_p after_stop')
    flagged = set()
    for rep in sorted(invalid.rep.unique()):
        observed, _ = generate(config, config['max_n'], int(rep))
        for row in looks[looks.rep == rep].itertuples(index=False):
            arms = observed.assignment.iloc[:int(row.n)]
            counts = [int((arms == 0).sum()), int((arms == 1).sum())]
            p = float(chisquare(counts).pvalue)
            if not math.isclose(p, float(row.srm_p), rel_tol=1e-10, abs_tol=1e-14):
                raise RuntimeError(f'SRM p mismatch: {row.scenario} {rep} {row.look}')
            if p < 0.001:
                flagged.add((row.scenario, int(rep)))
                print(row.scenario, rep, row.look, row.n, *counts, f'{p:.9g}', row.after_stop)
    if flagged != set(zip(invalid.scenario, invalid.rep)):
        raise RuntimeError('Flagged looks do not match invalid records')
    print('\nInvalid records:')
    print(invalid[['scenario', 'rep', 'stop_look', 'any_cross', 'error']].to_string(index=False))
    print('\nWorst-case bounds on any boundary crossing, not decision rates:')
    for scenario, group in reps.groupby('scenario'):
        valid = group[group.status == 'OK']
        if not valid.any_cross.isin(['True', 'False']).all():
            raise RuntimeError('Unexpected crossing value')
        k = int(valid.any_cross.eq('True').sum())
        n, unresolved = len(group), len(group) - len(valid)
        print(f'{scenario}: {k}/{n} to {k + unresolved}/{n}; unresolved={unresolved}')
    print('Bounds assign every unresolved record to either extreme; they do not resolve SRM or validate the decision rule.')

if __name__ == '__main__':
    main()
