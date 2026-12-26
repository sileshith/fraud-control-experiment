"""Original synthetic aggregate DGP. Truth is for validation only."""
import argparse
import hashlib
import json
import math
from pathlib import Path
import numpy as np
import pandas as pd

def load_config(path):
    raw = Path(path).read_bytes()
    return json.loads(raw), hashlib.sha256(raw).hexdigest()

def generate(c, n, rep=0, reduction=None):
    if n < 1 or rep < 0:
        raise ValueError("n must be positive and rep nonnegative")
    reduction = c["relative_loss_reduction"] if reduction is None else reduction
    if not 0 <= reduction <= 1:
        raise ValueError("reduction must be between 0 and 1")
    b = np.random.default_rng(np.random.SeedSequence([c["baseline_seed"], rep]))
    o = np.random.default_rng(np.random.SeedSequence([c["outcome_seed"], rep]))
    high = b.random(n) < c["high_risk_share"]
    pre = b.poisson(np.where(high, c["pre_count_high"], c["pre_count_low"]))
    attempts = 1 + b.poisson(c["attempts_poisson_mean"], n)
    keys = [f"{rep:06d}-{i:08d}" for i in range(n)]
    arms = np.array([int.from_bytes(hashlib.sha256((c["salt"] + k).encode()).digest(), "big") % 1000 < 500 for k in keys], dtype=int)
    p0 = np.where(high, c["fraud_probability_high"], c["fraud_probability_low"])
    u = o.random(n)
    sigma = math.sqrt(math.log1p(c["loss_cv"] ** 2))
    severity = o.lognormal(math.log(c["loss_mean"]) - sigma**2 / 2, sigma, n)
    y0 = severity * (u < p0)
    y1 = severity * (u < p0 * (1 - reduction))
    q0, q1 = c["completion_control"], c["completion_treatment"]
    if not (0 < q0 < 1 and 0 <= q1 <= 1):
        raise ValueError("invalid completion probabilities")
    completed0 = o.binomial(attempts, q0)
    if q1 <= q0:
        completed1 = o.binomial(completed0, q1 / q0)
    else:
        completed1 = completed0 + o.binomial(attempts - completed0, (q1 - q0) / (1 - q0))
    revenue0 = completed0 * c["revenue_per_completion"]
    revenue1 = completed1 * c["revenue_per_completion"]
    observed = pd.DataFrame({"customer_id": keys, "assignment": arms, "pre_count": pre, "attempts": attempts, "completed": np.where(arms == 1, completed1, completed0), "revenue": np.where(arms == 1, revenue1, revenue0), "loss": np.where(arms == 1, y1, y0)})
    truth = pd.DataFrame({"customer_id": keys, "loss0": y0, "loss1": y1, "completed0": completed0, "completed1": completed1, "revenue0": revenue0, "revenue1": revenue1})
    return observed, truth

def main():
    ap = argparse.ArgumentParser(description="Generate separate synthetic observed and validation-only files")
    ap.add_argument("--config", default="config/simulation.json")
    ap.add_argument("--n", type=int)
    ap.add_argument("--rep", type=int, default=0)
    ap.add_argument("--observed", required=True)
    ap.add_argument("--truth", required=True)
    ap.add_argument("--metadata", required=True)
    args = ap.parse_args()
    c, digest = load_config(args.config)
    n = args.n if args.n is not None else c["demo_n"]
    paths = [Path(args.observed), Path(args.truth), Path(args.metadata)]
    if len({p.resolve() for p in paths}) != 3 or any(p.exists() for p in paths):
        raise FileExistsError("outputs must be distinct new paths")
    observed, truth = generate(c, n, args.rep)
    for p in paths:
        p.parent.mkdir(parents=True, exist_ok=True)
    observed.to_csv(paths[0], index=False, mode="x")
    truth.to_csv(paths[1], index=False, mode="x")
    pbar = (1 - c["high_risk_share"]) * c["fraud_probability_low"] + c["high_risk_share"] * c["fraud_probability_high"]
    meta = {"synthetic": True, "validation_only": True, "config_sha256": digest, "config": c, "n": n, "rep": args.rep, "finite_sample_loss_ate": float((truth.loss1 - truth.loss0).mean()), "population_loss_ate": -c["relative_loss_reduction"] * pbar * c["loss_mean"]}
    with paths[2].open("x") as f:
        json.dump(meta, f, indent=2, sort_keys=True)
        f.write("\n")
    print("Synthetic observed, validation truth and metadata written to distinct paths.")

if __name__ == "__main__":
    main()
