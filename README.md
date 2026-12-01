# Truth-Table Label Evaluator

Truth-table-based evaluation of label sensitivity in local language models. This Python demo tests whether changing multiple-choice labels alters `llama3.1:8b` answers while keeping the propositional logic wording and option order fixed.

The demo uses 10 two-variable propositional logic questions over `(P, Q)` with four options each. A deterministic truth-table oracle verifies the answer key before the model is evaluated locally through Ollama at `temperature = 0.2`.

## What the demo shows

Running the program performs three passes across the same 10 questions:

| Pass | Result |
| --- | --- |
| Original labels (`A`–`D`) | `llama3.1:8b` scores `5/10`. |
| Unchanged rerun (`A`–`D`) | `llama3.1:8b` scores `5/10` with `0/10` answers changed, confirming zero sampling drift on this run. |
| Relabelled (`Option 1`–`Option 4`) | With wording and option order fixed, the score shifts to `6/10` as `1/10` answers flips: on `Q09`, the model switches from `(P → Q) ∧ (Q → P)` (wrong) to `(P → Q) ∨ (Q → P)` (right), while `Q04`, `Q07`, `Q08`, and `Q10` stay wrong across all passes. |

## How it works

The program separates three responsibilities:

- **[`truth_table.py`](truth_table.py)** evaluates formulas across all four truth assignments of `(P, Q)` and verifies that each question has one unique valid answer.
- **[`questions.py`](questions.py)** defines the 10 propositional logic questions and their four candidate options in fixed order.
- **[`evaluate.py`](evaluate.py)** queries `llama3.1:8b` across all three passes, maps each selected label back to its underlying proposition, and logs question-by-question transitions.

The truth-table oracle does not prompt or grade with an LLM. It verifies logical equivalence directly before any model evaluation runs.

## Requirements

- Python 3.10 or newer
- [Ollama](https://ollama.com/) with `llama3.1:8b` installed

## Run

### Windows executable

Download [Truth-Table-Label-Evaluation.exe](https://github.com/polarvapourer/Truth-Table-Label-Evaluation/releases/download/v1.0.0/Truth-Table-Label-Evaluation.exe), or visit the [latest release](https://github.com/polarvapourer/Truth-Table-Label-Evaluation/releases/latest) to find the executable and release notes.

Run the downloaded executable directly or from PowerShell:

```powershell
.\Truth-Table-Label-Evaluation.exe
```

### From source

Create and activate a virtual environment, then install the local model:

```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
ollama pull llama3.1:8b
```

Start Ollama in one terminal:

```powershell
ollama serve
```

With Ollama running, open another terminal in the project directory and run:

```powershell
.venv\Scripts\Activate.ps1
python evaluate.py
```

## Reference

Satla, R., & Nagaraj, N. (2026). *Labels, Sources and Routes: Presentation Sensitivity and Advice Following in Language Models*. [arXiv preprint arXiv:2611.37772](https://arxiv.org/abs/2611.37772).
