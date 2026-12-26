"""Manual synthetic batch only; never part of transaction authorization."""
import hashlib
import os
import subprocess
from datetime import datetime, timezone
from pathlib import Path
from airflow import DAG
from airflow.operators.python import PythonOperator
def synthetic_batch(**context):
    root = Path(os.environ["FRAUD_PROJECT_ROOT"]).resolve(strict=True)
    python = Path(os.environ["FRAUD_DEMO_PYTHON"]).resolve(strict=True)
    script = root / "scripts" / "run_demo.sh"
    if not script.is_file() or not python.is_file():
        raise ValueError("Missing demo script or Python executable")
    base = root / "outputs" / "airflow_demo"
    base.mkdir(parents=True, exist_ok=True)
    key = hashlib.sha256(context["run_id"].encode("utf-8")).hexdigest()[:24]
    out = base / key
    env = os.environ.copy()
    env["PYTHON"] = str(python)
    subprocess.run(["sh", str(script), str(out)], cwd=root, env=env, check=True)
    return str(out)
with DAG("fraud_synthetic_batch", schedule=None, start_date=datetime(2026, 12, 26, tzinfo=timezone.utc), catchup=False, max_active_runs=1, default_args={"retries": 0}, tags=["synthetic", "no-decision"]) as dag:
    PythonOperator(task_id="generate_qa_describe", python_callable=synthetic_batch)
