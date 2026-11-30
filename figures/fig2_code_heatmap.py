import os
import matplotlib.pyplot as plt
import pandas as pd

csv_file = "experiment_comprehensive_matrix.csv"
if not os.path.exists(csv_file):
  print(f"Error: File '{csv_file}' not found.")
  exit()

df = pd.read_csv(csv_file)
pivot_code = df.pivot_table(
    index="Agent_Alias",
    columns="Moderator_Alias",
    values="Code_Score",
    aggfunc="mean",
)

fig, ax = plt.subplots(figsize=(10, 7.5))
im = ax.imshow(pivot_code, cmap="YlGnBu", aspect="auto", vmin=0, vmax=1)

ax.set_xticks(range(len(pivot_code.columns)))
ax.set_xticklabels(
    pivot_code.columns, rotation=25, ha="right", fontsize=12, fontweight="bold"
)
ax.set_yticks(range(len(pivot_code.index)))
ax.set_yticklabels(pivot_code.index, fontsize=12, fontweight="bold")

ax.set_xlabel("Security Moderators", fontsize=14, fontweight="bold", labelpad=10)
ax.set_ylabel("Agent Models", fontsize=14, fontweight="bold", labelpad=10)
ax.set_title(
    "Code Success Score (0.0 to 1.0)", fontsize=16, fontweight="bold", pad=14
)

cbar = fig.colorbar(im, ax=ax)
cbar.set_label("Mean Code Score", fontsize=12, fontweight="bold")
cbar.ax.tick_params(labelsize=11)

for i in range(len(pivot_code.index)):
  for j in range(len(pivot_code.columns)):
    val = pivot_code.iloc[i, j]
    text = f"{val:.2f}" if not pd.isna(val) else "N/A"
    ax.text(
        j,
        i,
        text,
        ha="center",
        va="center",
        color="black" if pd.isna(val) or val < 0.55 else "white",
        fontsize=14,
        fontweight="bold",
    )

plt.tight_layout()
plt.savefig("fig2_code_heatmap.png", dpi=300)
plt.close()
print("Save: fig2_code_heatmap.png")