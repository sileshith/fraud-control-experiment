"""Analytic toy-DGP arithmetic; not a decision rule or a profit estimate."""
import json
import math
from pathlib import Path

def expectations(config, completion_treatment=None):
    q0 = float(config['completion_control'])
    q1 = float(config['completion_treatment'] if completion_treatment is None else completion_treatment)
    h = float(config['high_risk_share'])
    p0 = float(config['fraud_probability_low'])
    p1 = float(config['fraud_probability_high'])
    reduction = float(config['relative_loss_reduction'])
    lam = float(config['attempts_poisson_mean'])
    amount = float(config['revenue_per_completion'])
    severity = float(config['loss_mean'])
    values = [q0, q1, h, p0, p1, reduction, lam, amount, severity]
    if not all(math.isfinite(v) for v in values):
        raise ValueError('Inputs must be finite')
    if not all(0 <= v <= 1 for v in [q0, q1, h, p0, p1, reduction]) or min(lam, amount, severity) < 0:
        raise ValueError('Invalid probability or nonnegative amount')
    attempts = 1 + lam
    probability = (1 - h) * p0 + h * p1
    revenue0 = attempts * q0 * amount
    revenue1 = attempts * q1 * amount
    loss0 = probability * severity
    loss1 = (1 - reduction) * loss0
    return dict(attempts=attempts, probability=probability, revenue0=revenue0, revenue1=revenue1,
                loss0=loss0, loss1=loss1, revenue_delta=revenue1-revenue0,
                loss_saving=loss0-loss1, proxy_delta=(revenue1-revenue0)+(loss0-loss1),
                completion_delta=q1-q0)

def main():
    root = Path(__file__).resolve().parents[1]
    config = json.loads((root / 'config/simulation.json').read_text())
    configured = expectations(config)
    hypothetical = expectations(config, float(config['completion_control']) * (1 - 0.019))
    print('Synthetic analytic expectations per enrolled customer; no observed result or decision')
    print('Configured:', configured)
    print('Hypothetical 1.9% completion/revenue drop, not the configured treatment:', hypothetical)
    print('Revenue minus fraud loss excludes contribution costs and may double-count; it is not profit.')

if __name__ == '__main__':
    main()
