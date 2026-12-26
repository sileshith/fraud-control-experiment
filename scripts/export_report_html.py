"""Export the executed interim notebook to HTML and add reviewed image descriptions."""
from html import escape
from pathlib import Path
import subprocess
import sys
import nbformat
from report_alt import DESCRIPTIONS

notebook = Path("reports/fraud_experiment_interim.ipynb")
target = notebook.with_suffix(".html")
nb = nbformat.read(notebook, 4)
sources = [c.source for c in nb.cells if c.cell_type == "code" for o in c.get("outputs", []) if "image/png" in o.get("data", {})]
markers = ["plot_causal_path.py", "ax.bar(", "for name in", "guardrails = pd.DataFrame", "validation.png", "Sequential validation: original versus corrected"]
if len(sources) != len(markers) or any(m not in source for m, source in zip(markers, sources)):
    raise ValueError("figure order changed; review descriptions")
subprocess.run([sys.executable, "-m", "nbconvert", "--to", "html", str(notebook)], check=True)
html = target.read_text()
missing = 'alt="No description has been provided for this image"'
if html.count(missing) != len(DESCRIPTIONS):
    raise ValueError("image count or export template changed; review descriptions before publishing")
for description in DESCRIPTIONS:
    html = html.replace(missing, 'alt="' + escape(description, quote=True) + '"', 1)
if missing in html:
    raise ValueError("placeholder alt text remains")
target.write_text(html)
print("Added", len(DESCRIPTIONS), "image descriptions to", target)
