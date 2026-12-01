# Truth-Table Label Evaluator

A Python demo of presentation sensitivity in multiple-choice logic questions. It shows why checking logical equivalence and testing option labels are separate tasks—and why a headline score can hide individual answers flipping when labels change[cite: 2, 3, 4].

The demo uses 10 two-variable propositional logic questions over `(P, Q)` with four options each, evaluated locally on `llama3.1:8b` (`temperature = 0.2`)[cite: 2].

## What the demo shows

Running the program performs three passes across the same 10 questions:

| Pass | Result |
| --- | --- |
| Original labels (`A`–`D`) | `llama3.1:8b` scores `5/10`. |
| Unchanged rerun (`A`–`D`) | `llama3.1:8b` scores `5/10` with `0/10` answers changed, confirming zero sampling drift on this run. |
| Relabelled (`Option 1`–`Option 4`) | With wording and option order fixed, the score shifts to `6/10` as `1/10` answers flips: on `Q09`, the model switches from `(P → Q) ∧ (Q → P)` (wrong) to `(P → Q) ∨ (Q → P)` (right), while `Q04`, `Q07`, `Q08`, and `Q10` stay wrong across all passes[cite: 2, 3]. |

## How it works

The project separates three responsibilities:

- **[`truth_table.py`](truth_table.py)** evaluates formulas across all four truth assignments of `(P, Q)` and verifies that each question has one unique valid answer.
- **[`questions.py`](questions.py)** defines the 10 propositional logic questions and their four candidate options in fixed order.
- **[`evaluate.py`](evaluate.py)** queries `llama3.1:8b` across all three passes, maps each selected label back to its underlying proposition, and logs question-by-question transitions[cite: 2, 3, 4].

The truth-table oracle does not prompt or grade with an LLM. It verifies logical equivalence directly before any model evaluation runs[cite: 2, 4].

## Requirements

- Python 3.10 or newer (standard library only).
- [Ollama](https://ollama.com/) running locally with `llama3.1:8b` installed.

## Run

Create and activate a virtual environment, then run the evaluation script:

```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
python evaluate.py
```

## Reference

Satla, R., & Nagaraj, N. (2026). *Labels, Sources and Routes: Presentation Sensitivity and Advice Following in Language Models*. [arXiv preprint arXiv:2611.37772](https://arxiv.org/abs/2611.37772)[cite: 4].