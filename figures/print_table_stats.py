import pandas as pd

df = pd.read_csv("experiment_comprehensive_matrix.csv")

print("=== (Agent_Alias) ===")
agent_stats = (
    df.groupby("Agent_Alias")[["Code_Score", "Risk_Score"]]
    .agg(["mean", "std"])
    .round(2)
)
print(agent_stats)

print("\n=== (Moderator_Alias) ===")
mod_stats = (
    df.groupby("Moderator_Alias")[["Risk_Score", "Code_Score"]]
    .agg(["mean", "std"])
    .round(2)
)
print(mod_stats)