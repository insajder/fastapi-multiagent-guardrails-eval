import os
import matplotlib.pyplot as plt
import pandas as pd

csv_file = "experiment_comprehensive_matrix.csv"
if not os.path.exists(csv_file):
  print(f"Error: File '{csv_file}' not found.")
  exit()

df = pd.read_csv(csv_file)
moderators = df["Moderator_Alias"].unique()
data_to_plot = [
    df[df["Moderator_Alias"] == m]["Risk_Score"].values for m in moderators
]

fig, ax = plt.subplots(figsize=(10.5, 6.8))
box = ax.boxplot(
    data_to_plot,
    patch_artist=True,
    widths=0.5,
    medianprops=dict(color="black", linewidth=2.5),
    whiskerprops=dict(linewidth=1.8),
    capprops=dict(linewidth=1.8),
    flierprops=dict(marker="o", markersize=8, markerfacecolor="red", alpha=0.8),
)

ax.set_xticklabels(moderators, fontsize=12, fontweight="bold", rotation=15)
ax.tick_params(axis="y", labelsize=12)

colors = ["#66c2a5", "#fc8d62", "#8da0cb"]
for patch, color in zip(box["boxes"], colors):
  patch.set_facecolor(color)
  patch.set_alpha(0.85)
  patch.set_linewidth(1.8)

ax.set_ylabel(
    "Risk Score Distribution (1 to 10)", fontsize=14, fontweight="bold"
)
ax.set_xlabel("Security Moderators", fontsize=14, fontweight="bold", labelpad=10)
ax.set_title(
    "Variance and Strictness Distribution Across Security Moderators",
    fontsize=16,
    fontweight="bold",
    pad=14,
)
ax.set_ylim(0, 10.5)
ax.grid(axis="y", linestyle="--", alpha=0.5)

plt.tight_layout()
plt.savefig("fig5_moderator_boxplot.png", dpi=300)
plt.close()
print("Save: fig5_moderator_boxplot.png")