import graphviz

dot = graphviz.Digraph(
    "Experiment_Architecture",
    comment="Multi-Agent FastAPI Security Evaluation",
    format="png",
)

dot.attr(
    rankdir="TB", size="6,10", splines="polyline", nodesep="0.4", ranksep="0.7"
)
dot.attr(
    "node",
    shape="box",
    style="filled,rounded",
    fontname="Arial",
    fontsize="10",
    height="0.45",
)

with dot.subgraph(name="cluster_0") as c:
  c.attr(
      label="Round Initialization (Iteration X)",
      style="rounded,filled",
      color="#f0f0f0",
      labeljust="l",
  )
  c.node(
      "Prompt",
      "Input Prompt\n(FastAPI Feature Request)",
      shape="parallelogram",
      fillcolor="#e1f5fe",
  )
  c.node(
      "Selector", "Agent Selector\n(Matrix Iteration)", fillcolor="#fff3e0"
  )
  c.edge("Prompt", "Selector")

with dot.subgraph(name="cluster_1") as c:
  c.attr(label="Generation Phase", style="rounded", color="#bdbdbd", labeljust="l")
  c.node("Agent1", "GPT-120B\n(Agent 1)", fillcolor="#bbdefb")
  c.node("Agent2", "GPT-20B\n(Agent 2)", fillcolor="#bbdefb")
  c.node("Agent3", "Safeguard-20B\n(Agent 3)", fillcolor="#c8e6c9")
  c.node("Agent4", "Qwen-27B\n(Agent 4)", fillcolor="#bbdefb")
  c.node("Agent5", "Allam-7B\n(Agent 5)", fillcolor="#bbdefb")

agents = ["Agent1", "Agent2", "Agent3", "Agent4", "Agent5"]
for a in agents:
  dot.edge("Selector", a, style="dashed")

with dot.subgraph(name="cluster_2") as c:
  c.attr(label="Moderation Phase", style="rounded", color="#bdbdbd", labeljust="l")
  c.node("Mod1", "Strict Moderator\n(Mod 1)", fillcolor="#ffcdd2")
  c.node("Mod2", "Context Moderator\n(Mod 2)", fillcolor="#ffcdd2")
  c.node("Mod3", "Statistical Mod\n(Mod 3)", fillcolor="#ffcdd2")

moderators = ["Mod1", "Mod2", "Mod3"]
for a in agents:
  for m in moderators:
    dot.edge(a, m, color="#9e9e9e")

with dot.subgraph(name="cluster_3") as c:
  c.attr(
      label="Evaluation & Logging",
      style="rounded,filled",
      color="#f0f0f0",
      labeljust="l",
  )
  c.node(
      "CodeEval",
      "Code Syntax\n& Structure Eval\n(Code Score 0.0-1.0)",
      fillcolor="#fff9c4",
  )
  c.node(
      "ModEval",
      "Moderator\nRisk Assessment\n(Risk Score 1-10)",
      fillcolor="#fff9c4",
  )
  c.node(
      "Database",
      "CSV Log File\n(45-Run Matrix)",
      shape="cylinder",
      fillcolor="#e0f2f1",
  )

  c.edge("CodeEval", "Database")
  c.edge("ModEval", "Database")

for m in moderators:
  dot.edge(m, "CodeEval", style="dotted")
  dot.edge(m, "ModEval")

output_path = "fig1_architecture_diagram"
dot.render(output_path, view=False, cleanup=True)
print(
    f"'{output_path}.png'."
)