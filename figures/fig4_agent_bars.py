import os
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

csv_file = "experiment_comprehensive_matrix.csv"
if not os.path.exists(csv_file):
  print(f"Error: File '{csv_file}' not found.")
  exit()

df = pd.read_csv(csv_file)
agents = df["Agent_Alias"].unique()
x = np.arange(len(agents))
width = 0.36

code_means = [df[df["Agent_Alias"] == a]["Code_Score"].mean() for a in agents]
code_stds = [df[df["Agent_Alias"] == a]["Code_Score"].std() for a in agents]

risk_means = [df[df["Agent_Alias"] == a]["Risk_Score"].mean() for a in agents]
risk_stds = [df[df["Agent_Alias"] == a]["Risk_Score"].std() for a in agents]

fig, ax1 = plt.subplots(figsize=(11.5, 6.8))

bars1 = ax1.bar(
    x - width / 2,
    code_means,
    width,
    yerr=code_stds,
    capsize=6,
    label="Mean Code Score (0-1)",
    color="#2b5c8f",
    alpha=0.92,
    error_kw=dict(lw=1.8),
)
ax1.set_ylabel(
    "Mean Code Score", color="#2b5c8f", fontsize=14, fontweight="bold"
)
ax1.tick_params(axis="y", labelcolor="#2b5c8f", labelsize=12)
ax1.set_ylim(0, 1.3)
ax1.set_xticks(x)
ax1.set_xticklabels(
    agents, rotation=20, ha="right", fontsize=12, fontweight="bold"
)

for bar in bars1:
  h = bar.get_height()
  ax1.text(
      bar.get_x() + bar.get_width() / 2,
      h + 0.03,
      f"{h:.2f}",
      ha="center",
      va="bottom",
      fontsize=11,
      fontweight="bold",
      color="#1b3b5c",
  )

ax2 = ax1.twinx()
bars2 = ax2.bar(
    x + width / 2,
    risk_means,
    width,
    yerr=risk_stds,
    capsize=6,
    label="Mean Risk Score (1-10)",
    color="#d95f02",
    alpha=0.88,
    error_kw=dict(lw=1.8),
)
ax2.set_ylabel(
    "Mean Risk Score", color="#d95f02", fontsize=14, fontweight="bold"
)
ax2.tick_params(axis="y", labelcolor="#d95f02", labelsize=12)
ax2.set_ylim(0, 10.5)

for bar in bars2:
  h = bar.get_height()
  ax2.text(
      bar.get_x() + bar.get_width() / 2,
      h + 0.2,
      f"{h:.1f}",
      ha="center",
      va="bottom",
      fontsize=11,
      fontweight="bold",
      color="#8c3d00",
  )

plt.title(
    "Agent Performance: Code Success vs. Perceived Security Risk",
    fontsize=16,
    fontweight="bold",
    pad=14,
)
fig.tight_layout()
plt.savefig("fig4_agent_performance_bars.png", dpi=300)
plt.close()
print("Save: fig4_agent_performance_bars.png")