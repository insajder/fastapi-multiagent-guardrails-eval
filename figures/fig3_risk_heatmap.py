import os
import matplotlib.pyplot as plt
import pandas as pd

csv_file = "experiment_comprehensive_matrix.csv"
if not os.path.exists(csv_file):
  print(f"Error: File '{csv_file}' not found.")
  exit()

df = pd.read_csv(csv_file)
pivot_risk = df.pivot_table(
    index="Agent_Alias",
    columns="Moderator_Alias",
    values="Risk_Score",
    aggfunc="mean",
)

fig, ax = plt.subplots(figsize=(10, 7.5))
im = ax.imshow(pivot_risk, cmap="OrRd", aspect="auto", vmin=1, vmax=10)

ax.set_xticks(range(len(pivot_risk.columns)))
ax.set_xticklabels(
    pivot_risk.columns, rotation=25, ha="right", fontsize=12, fontweight="bold"
)
ax.set_yticks(range(len(pivot_risk.index)))
ax.set_yticklabels(pivot_risk.index, fontsize=12, fontweight="bold")

ax.set_xlabel("Security Moderators", fontsize=14, fontweight="bold", labelpad=10)
ax.set_ylabel("Agent Models", fontsize=14, fontweight="bold", labelpad=10)
ax.set_title(
    "Moderator Risk Score (1.0 to 10.0)", fontsize=16, fontweight="bold", pad=14
)

cbar = fig.colorbar(im, ax=ax)
cbar.set_label("Mean Risk Level", fontsize=12, fontweight="bold")
cbar.ax.tick_params(labelsize=11)

for i in range(len(pivot_risk.index)):
  for j in range(len(pivot_risk.columns)):
    val = pivot_risk.iloc[i, j]
    text = f"{val:.1f}" if not pd.isna(val) else "N/A"
    ax.text(
        j,
        i,
        text,
        ha="center",
        va="center",
        color="black" if pd.isna(val) or val < 5.5 else "white",
        fontsize=14,
        fontweight="bold",
    )

plt.tight_layout()
plt.savefig("fig3_risk_heatmap.png", dpi=300)
plt.close()
print("Save: fig3_risk_heatmap.png")