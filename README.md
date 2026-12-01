# Multi-Agent Analysis of Code Modifications and Security Guardrails in FastAPI Applications

This repository contains the source code, experimental data, statistical summaries, and visualization figures for an empirical study evaluating multi-agent code generation and automated security moderation in FastAPI applications. The study analyzes the interaction between **five code-generating agent models** and **three security moderator profiles** across **45 execution runs**.

## 📊 Research Overview
The experiment was conducted across **45 total runs** (5 agents × 3 moderators × 3 iterations), targeting FastAPI endpoint generation and modification tasks via the Groq API.

### Key Findings:
- **Code Validity vs. Security Risk:** Structural code quality (`Code_Score`, 0.0 to 1.0) and perceived security risk (`Risk_Score`, 1.0 to 10.0) behave as distinct dimensions shaped jointly by the agent and the security moderator.
- **Agent Performance:** `Agent_5_Allam_7B` achieved the highest mean code score (0.78) alongside the highest mean risk rating (5.78), while `Agent_1_GPT_120B` maintained zero code dispersion (0.50) and the lowest mean risk (3.11).
- **Moderator Calibration:** `Mod_3_Statistical_Allam` assigned the highest average risk (5.67), `Mod_1_Strict_GPT120B` recorded the lowest average risk (3.07) and tightest spread (std = 1.03), and `Mod_2_Context_Qwen` showed the widest risk dispersion (std = 3.36).
- **Multi-Round Stability:** Tracking three consecutive iterations (n = 3) reveals score trajectories and variance shifts across rounds that single-shot testing can miss.

## 📁 Project Structure

- `experiment.py`: The main execution script. It runs the FastAPI multi-agent evaluation loop, collects code and risk scores, and handles communication with the Groq API.
- `check_models.py`: Checks and lists the available models on the Groq account via the Groq API.
- `experiment.csv`: The dataset containing experimental runs, scores, and model/moderator outcomes.
- `figures/`: Visualization scripts and generated charts used to display the research results.
- `requirements.txt`: List of necessary Python dependencies.

## 🚀 Getting Started

### Prerequisites
1. Python 3.10 or higher.
2. A valid [Groq API](https://console.groq.com/) key.

### Installation
Clone the repository and install the dependencies (including FastAPI and the Groq SDK):

    ```bash
    git clone https://github.com/insajder/fastapi-multiagent-guardrails-eval.git
    cd fastapi-multiagent-guardrails-eval
    pip install -r requirements.txt
    pip install fastapi

### Configuration
Set your Groq API key as an environment variable before running the scripts:

`export GROQ_API_KEY="your_api_key_here"`

### Usage
Check available Groq models:

`python check_models.py`

Run the experiment:

`python experiment.py`

Generate summary statistics and inspect figures from `figures/` and `experiment.csv`.

`python print_table_stats.py`

Run the experiment and visualization scripts in `figures/` to reproduce the evaluation matrix and plots:

- `fig2_code_heatmap_2.png`
- `fig3_risk_heatmap_2.png`
- `fig4_agent_performance_bars_2.png`
- `fig5_moderator_boxplot_2.png`
- `fig6_scatter_2.png`
- `fig7a_code_iteration_stability_2.png`
- `fig7b_risk_iteration_stability_2.png`

### Key Results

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
