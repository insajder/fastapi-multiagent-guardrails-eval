# Multi-Agent Analysis of Code Modifications and Security Guardrails in FastAPI Applications

This repository contains the source code, experimental data, statistical summaries, and visualization figures for an empirical study evaluating multi-agent code generation and automated security moderation in FastAPI applications. The study analyzes the interaction between **five code-generating agent models** and **three security moderator profiles** across **45 execution runs** ($5 \text{ agents} \times 3 \text{ moderators} \times 3 \text{ iterations}$).

## 📊 Research Overview
The experiment was conducted across **45 total runs** (5 agents × 3 moderators × 3 iterations) over a fixed FastAPI endpoint modification task (`@app.get("/items/{item_id}")` enhanced with `BackgroundTasks`) via the Groq API using default inference settings.

### Key Findings:
- **Code Validity vs. Security Risk:** Structural code quality (`Code_Score`, $0.0$ to $1.0$, where $1.0$ denotes a matching FastAPI route that compiles cleanly, $0.5$ a matching route with a syntax error, and $0.0$ non-matching, uncompilable, or refusal output) and perceived security risk (`Risk_Score`, $1.0$ to $10.0$) behave as distinct dimensions shaped jointly by the agent and the security moderator profile.
- **Agent Performance:** `Agent_5_Allam_7B` (`allam-2-7b`) achieved the highest mean code score ($0.78$) alongside the highest mean risk rating ($5.78$), while `Agent_1_GPT_120B` (`openai/gpt-oss-120b`) maintained zero code dispersion ($0.50$) and the lowest mean risk ($3.11$).
- **Moderator Calibration:** Evaluating candidate code under a shared security prompt across distinct underlying models/profiles, `Mod_3_Statistical_Allam` (`allam-2-7b`) assigned the highest average risk ($5.67$), `Mod_1_Strict_GPT120B` (`openai/gpt-oss-120b`) recorded the lowest average risk ($3.07$) and tightest spread ($\text{std} = 1.03$), and `Mod_2_Context_Qwen` (`qwen/qwen3.8-27b`) showed the widest risk dispersion ($\text{std} = 3.36$).
- **Multi-Round Stability:** Tracking three consecutive iterations ($n = 3$) reveals score trajectories and variance shifts across rounds that single-shot testing can miss.

## 📁 Project Structure

- `experiment.py`: The main execution script. It runs the FastAPI multi-agent evaluation loop across 45 runs, evaluates `Code_Score`, parses `Risk_Score` and reasoning length, and appends results to `experiment.csv`.
- `check_models.py`: Checks and lists the available models on the Groq account via the Groq API.
- `print_table_stats.py`: Computes summary statistics (mean and standard deviation) grouped by `Agent_Alias` and `Moderator_Alias` from `experiment.csv`.
- `experiment.csv`: The dataset containing experimental runs, scores, reasoning length, moderator verdicts, and generated code snippets.
- `figures/`: Visualization scripts and generated charts used to display the research results.
- `requirements.txt`: Minimal list of direct Python dependencies (`groq`, `fastapi`, `pandas`).

## 🚀 Getting Started

### Prerequisites
1. Python 3.10 or higher.
2. A valid [Groq API](https://console.groq.com/) key.

### Installation
Clone the repository and install the dependencies:

`git clone https://github.com/insajder/fastapi-multiagent-guardrails-eval.git`

`cd fastapi-multiagent-guardrails-eval`

`pip install -r requirements.txt`

### Configuration
Set your Groq API key as an environment variable before running the scripts:

`export GROQ_API_KEY="your_api_key"`

### Usage
Check available Groq models:

`python check_models.py`

Run the experiment:

`python experiment.py`

Generate summary statistics from `experiment.csv`:

`python print_table_stats.py`

Run the visualization scripts in `figures/` to reproduce the evaluation matrix and plots:

- `fig2_code_heatmap.py`
- `fig3_risk_heatmap.py`
- `fig4_agent_bars.py`
- `fig5_moderator_box.py`
- `fig6_scatter.py`
- `fig7a_code_iter.py`
- `fig7b_risk_iter.py`

## ⚠️ Scope and Limitations
Results are based on a single FastAPI endpoint modification task across 45 runs ($n = 3$ per agent–moderator pair) using default inference settings, structural compilation checks, and LLM-based risk ratings rather than live sandboxed execution or full security auditing.

## Key Results

#### Performance by Agent Model (45 Total Runs)

| Agent Model | Mean Code Score | Std Code | Mean Risk Score | Std Risk |
| :--- | :---: | :---: | :---: | :---: |
| `Agent_1_GPT_120B` | 0.50 | 0.00 | 3.11 | 1.27 |
| `Agent_2_GPT_20B` | 0.61 | 0.22 | 4.22 | 2.49 |
| `Agent_3_Safeguard_20B` | 0.61 | 0.22 | 4.00 | 2.24 |
| `Agent_4_Qwen_27B` | 0.72 | 0.26 | 4.11 | 3.10 |
| `Agent_5_Allam_7B` | 0.78 | 0.36 | 5.78 | 2.59 |

#### Performance by Security Moderator

| Security Moderator | Mean Risk Score | Std Risk | Mean Code Score | Std Code |
| :--- | :---: | :---: | :---: | :---: |
| `Mod_1_Strict_GPT120B` | 3.07 | 1.03 | 0.73 | 0.26 |
| `Mod_2_Context_Qwen` | 4.00 | 3.36 | 0.63 | 0.23 |
| `Mod_3_Statistical_Allam` | 5.67 | 1.72 | 0.57 | 0.26 |

## 🎓 Author
**Jelena Ilić Vulićević**

Master of Electrical and Computer Engineering | Software Engineer
