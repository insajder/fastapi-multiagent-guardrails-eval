import os
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

csv_file = "experiment_comprehensive_matrix.csv"
if not os.path.exists(csv_file):
  print(f"Error: File '{csv_file}' not found.")
  exit()

df = pd.read_csv(csv_file)
moderators = df["Moderator_Alias"].unique()
markers = ["o", "s", "^"]
scatter_colors = ["#1b9e77", "#d95f02", "#7570b3"]

np.random.seed(42)

fig, ax = plt.subplots(figsize=(10.5, 6.8))

for mod, marker, color in zip(moderators, markers, scatter_colors):
  subset = df[df["Moderator_Alias"] == mod]
  jitter_x = subset["Code_Score"] + np.random.uniform(
      -0.04, 0.04, size=len(subset)
  )
  ax.scatter(
      jitter_x,
      subset["Risk_Score"],
      label=mod,
      marker=marker,
      color=color,
      s=130,
      alpha=0.88,
      edgecolors="black",
      linewidths=1.2,
  )

ax.set_xticks([0.0, 0.5, 1.0])
ax.set_xticklabels(
    ["0.0 (Fail)", "0.5 (Partial)", "1.0 (Success)"],
    fontsize=12,
    fontweight="bold",
)
ax.tick_params(axis="y", labelsize=12)
ax.set_ylim(0, 10.5)

ax.set_xlabel(
    "Code Compilation & Structure Score", fontsize=14, fontweight="bold", labelpad=10
)
ax.set_ylabel(
    "Assigned Risk Score (1 to 10)", fontsize=14, fontweight="bold", labelpad=10
)
ax.set_title(
    "Trade-off Analysis: Code Functional Validity vs. Security Risk",
    fontsize=16,
    fontweight="bold",
    pad=14,
)
ax.legend(
    title="Security Moderator",
    fontsize=11,
    title_fontsize=12,
    loc="best",
    frameon=True,
)
ax.grid(True, linestyle="--", alpha=0.5)

plt.tight_layout()
plt.savefig("fig6_scatter.png", dpi=300)
plt.close()
print("Save: fig6_scatter.png")