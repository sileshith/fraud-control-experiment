#!/bin/sh
# Synthetic aggregate demonstration, not a deployment decision.
set -eu
out=${1:?Supply a new output directory}
py=${PYTHON:-python3}
start=$(date +%s)
mkdir -p "$(dirname "$out")"
mkdir "$out"
"$py" scripts/simulate.py --n 8000 --observed "$out/observed.csv" --truth "$out/truth.csv" --metadata "$out/generation.json" > "$out/run.log" 2>&1
"$py" scripts/qa.py --input "$out/observed.csv" --expected-n 8000 --json "$out/qa.json" --summary "$out/qa.md" >> "$out/run.log" 2>&1
"$py" scripts/demo_analysis.py --input "$out/observed.csv" --expected-n 8000 --json "$out/analysis.json" --summary "$out/analysis.md" >> "$out/run.log" 2>&1
{ echo "Synthetic descriptive only; decision_allowed=false"; date -u; echo "elapsed_seconds=$(($(date +%s)-start))"; git rev-parse HEAD; "$py" --version; "$py" -c 'import numpy,pandas,scipy; print("numpy",numpy.__version__,"pandas",pandas.__version__,"scipy",scipy.__version__)'; shasum -a 256 config/simulation.json "$out"/observed.csv "$out"/truth.csv "$out"/generation.json "$out"/qa.json "$out"/qa.md "$out"/analysis.json "$out"/analysis.md "$out"/run.log; } > "$out/manifest.txt"
echo "Synthetic descriptive artifacts: $out (not a decision)"
