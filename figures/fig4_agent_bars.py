import os
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

csv_file = "experiment.csv"
if not os.path.exists(csv_file):
    print(f"Error: File '{csv_file}' not found.")
    exit()

df = pd.read_csv(csv_file)
agents = df["Agent_Alias"].unique()
x = np.arange(len(agents))
width = 0.36

code_means = np.array([df[df["Agent_Alias"] == a]["Code_Score"].mean() for a in agents])
code_stds = np.array([df[df["Agent_Alias"] == a]["Code_Score"].std() for a in agents])

risk_means = np.array([df[df["Agent_Alias"] == a]["Risk_Score"].mean() for a in agents])
risk_stds = np.array([df[df["Agent_Alias"] == a]["Risk_Score"].std() for a in agents])

fig, ax1 = plt.subplots(figsize=(12.2, 7.0))

bars1 = ax1.bar(
    x - width / 2,
    code_means,
    width,
    yerr=code_stds,
    capsize=6,
    label="Mean Code Score (0.0–1.0)",
    color="#2b5c8f",
    alpha=0.92,
    error_kw=dict(lw=1.8, ecolor="#152c44"),
)
ax1.set_ylabel(
    "Mean Code Score (0.0–1.0)", color="#2b5c8f", fontsize=13, fontweight="bold"
)
ax1.tick_params(axis="y", labelcolor="#2b5c8f", labelsize=11.5)
ax1.set_ylim(0, 1.45)
ax1.set_xticks(x)
ax1.set_xticklabels(
    agents, rotation=20, ha="right", fontsize=11.5, fontweight="bold"
)
ax1.grid(axis="y", linestyle="--", alpha=0.35, zorder=0)
ax1.set_axisbelow(True)

label_box = dict(
    boxstyle="round,pad=0.18",
    facecolor="white",
    edgecolor="none",
    alpha=0.82,
)

for bar, std in zip(bars1, code_stds):
    h = bar.get_height()
    y_pos = min(h + (0.0 if np.isnan(std) else std) + 0.035, 1.38)
    ax1.text(
        bar.get_x() + bar.get_width() / 2,
        y_pos,
        f"{h:.2f}",
        ha="center",
        va="bottom",
        fontsize=10.5,
        fontweight="bold",
        color="#1b3b5c",
        bbox=label_box,
        zorder=5,
    )

ax2 = ax1.twinx()
bars2 = ax2.bar(
    x + width / 2,
    risk_means,
    width,
    yerr=risk_stds,
    capsize=6,
    label="Mean Risk Score (1.0–10.0)",
    color="#d95f02",
    alpha=0.88,
    error_kw=dict(lw=1.8, ecolor="#6e2f00"),
)
ax2.set_ylabel(
    "Mean Risk Score (1.0–10.0)", color="#d95f02", fontsize=13, fontweight="bold"
)
ax2.tick_params(axis="y", labelcolor="#d95f02", labelsize=11.5)
ax2.set_ylim(0, 11.5)

for bar, std in zip(bars2, risk_stds):
    h = bar.get_height()
    y_pos = min(h + (0.0 if np.isnan(std) else std) + 0.25, 10.9)
    ax2.text(
        bar.get_x() + bar.get_width() / 2,
        y_pos,
        f"{h:.1f}",
        ha="center",
        va="bottom",
        fontsize=10.5,
        fontweight="bold",
        color="#8c3d00",
        bbox=label_box,
        zorder=5,
    )

# Zajednička legenda da se jasno vidi šta je plavo, a šta narandžasto
handles1, labels1 = ax1.get_legend_handles_labels()
handles2, labels2 = ax2.get_legend_handles_labels()
ax1.legend(
    handles1 + handles2,
    labels1 + labels2,
    loc="upper left",
    frameon=True,
    facecolor="white",
    edgecolor="#cccccc",
    fontsize=10.5,
)

plt.title(
    "Agent Performance: Code Success vs. Perceived Security Risk",
    fontsize=15,
    fontweight="bold",
    pad=14,
)
fig.tight_layout()
plt.savefig("fig4_agent_performance_bars.png", dpi=300, bbox_inches="tight")
plt.close()
print("Saved: fig4_agent_performance_bars.png")