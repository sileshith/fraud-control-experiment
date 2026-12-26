"""Render a conceptual, synthetic-only pathway diagram for the report."""
from pathlib import Path
import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch

fig, ax = plt.subplots(figsize=(10.5, 3.4))
fig.patch.set_facecolor("white")
ax.set(xlim=(0, 10.5), ylim=(0, 3.2))
ax.axis("off")
def box(x, y, w, h, label, fill):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.04,rounding_size=0.12",
                                facecolor=fill, edgecolor="#264653", linewidth=1.5))
    ax.text(x + w/2, y + h/2, label, ha="center", va="center", color="#173541", fontsize=10)
def arrow(start, end, style="solid", rad=0):
    ax.add_patch(FancyArrowPatch(start, end, arrowstyle="-|>", mutation_scale=13, linewidth=1.4,
                                 linestyle=style, color="#264653", connectionstyle=f"arc3,rad={rad}"))
box(0.2, 1.25, 1.55, 0.65, "First eligible\ncustomer", "#f8efe6")
box(2.2, 1.25, 1.65, 0.65, "Random\nassignment", "#f8efe6")
box(4.3, 1.25, 1.65, 0.65, "Verification\npolicy", "#f9d8c9")
box(7.2, 2.05, 2.8, 0.65, "Completion / revenue", "#f8efe6")
box(7.2, 0.5, 2.8, 0.65, "Matured fraud loss", "#f8efe6")
box(2.2, 0.15, 1.65, 0.65, "Pre-period\ncovariate", "#edf3f4")
arrow((1.75, 1.575), (2.2, 1.575))
arrow((3.85, 1.575), (4.3, 1.575))
arrow((5.95, 1.75), (7.2, 2.375))
arrow((5.95, 1.4), (7.2, 0.825))
arrow((3.85, 0.45), (7.2, 0.55), "dashed", 0.18)
ax.text(0.2, 3.05, "Conceptual pathway · not an observed effect", fontsize=13, weight="bold", color="#a5401e")
ax.text(0.2, -0.05, "Dashed: predictive association, not necessarily causal. Verification and completion are post-assignment.", fontsize=9, color="#264653")
out = Path("reports/figures")
out.mkdir(parents=True, exist_ok=True)
fig.savefig(out / "causal_path.png", dpi=180, bbox_inches="tight")
fig.savefig(out / "causal_path.svg", bbox_inches="tight")
plt.close(fig)
