import os
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

csv_file = "experiment_comprehensive_matrix.csv"
if not os.path.exists(csv_file):
  print(f"Error: File '{csv_file}' not found.")
  exit()

df = pd.read_csv(csv_file)
if "Iteration" in df.columns:
  iter_col = "Iteration"
else:
  df["Iter_Calc"] = np.repeat([1, 2, 3], 15)[: len(df)]
  iter_col = "Iter_Calc"

agents = df["Agent_Alias"].unique()

fig, ax = plt.subplots(figsize=(11, 6.5))

for agent in agents:
  sub = df[df["Agent_Alias"] == agent].groupby(iter_col)["Code_Score"].mean()
  ax.plot(
      sub.index, sub.values, marker="o", markersize=9, linewidth=2.6, label=agent
  )

ax.set_title(
    "Code Score Consistency Across Iterations",
    fontsize=16,
    fontweight="bold",
    pad=14,
)
ax.set_xlabel("Experiment Iteration", fontsize=14, fontweight="bold", labelpad=10)
ax.set_ylabel("Mean Code Score", fontsize=14, fontweight="bold", labelpad=10)
ax.set_xticks([1, 2, 3])
ax.set_xticklabels(
    ["Iteration 1", "Iteration 2", "Iteration 3"], fontsize=12, fontweight="bold"
)
ax.tick_params(axis="y", labelsize=12)
ax.set_ylim(-0.05, 1.12)
ax.grid(True, linestyle="--", alpha=0.5)
ax.legend(
    bbox_to_anchor=(1.02, 1),
    loc="upper left",
    title="Agent Models",
    fontsize=11,
    title_fontsize=12,
)

plt.tight_layout()
plt.savefig("fig7a_code_iteration_stability.png", dpi=300)
plt.close()
print("Save: fig7a_code_iteration_stability.png")