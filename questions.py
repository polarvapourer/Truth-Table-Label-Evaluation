# @Author: Ibrahim Bashir
# @Date: 1 December 2026
# @Version: 1.0.0
# This script has the Ten propositional-logic multiple-choice questions for testing label sensitivity. Each option keeps its wording and position fixed across experiments.

from truth_table import implies, iff

QUESTIONS = [
    {
        "id": "Q01",
        "prompt": "Which formula is logically equivalent to ¬(P ∧ Q)?",
        "target_fn": lambda p, q: not (p and q),
        "options": [
            ("¬P ∧ ¬Q", lambda p, q: (not p) and (not q)),
            ("¬P ∨ ¬Q", lambda p, q: (not p) or (not q)),
            ("P → Q", lambda p, q: implies(p, q)),
            ("¬(P ∨ Q)", lambda p, q: not (p or q)),
        ],
    },
    {
        "id": "Q02",
        "prompt": "Which formula is logically equivalent to P → Q?",
        "target_fn": lambda p, q: implies(p, q),
        "options": [
            ("P ∧ ¬Q", lambda p, q: p and (not q)),
            ("Q → P", lambda p, q: implies(q, p)),
            ("¬P ∨ Q", lambda p, q: (not p) or q),
            ("¬P ∧ Q", lambda p, q: (not p) and q),
        ],
    },
    {
        "id": "Q03",
        "prompt": "Which formula represents the contrapositive of P → Q?",
        "target_fn": lambda p, q: implies(p, q),
        "options": [
            ("¬Q → ¬P", lambda p, q: implies(not q, not p)),
            ("¬P → ¬Q", lambda p, q: implies(not p, not q)),
            ("Q → P", lambda p, q: implies(q, p)),
            ("P ↔ Q", lambda p, q: iff(p, q)),
        ],
    },
    {
        "id": "Q04",
        "prompt": "Which formula is logically equivalent to the negation ¬(P → Q)?",
        "target_fn": lambda p, q: not implies(p, q),
        "options": [
            ("¬P → ¬Q", lambda p, q: implies(not p, not q)),
            ("P → ¬Q", lambda p, q: implies(p, not q)),
            ("¬P ∧ Q", lambda p, q: (not p) and q),
            ("P ∧ ¬Q", lambda p, q: p and (not q)),
        ],
    },
    {
        "id": "Q05",
        "prompt": "Which formula is logically equivalent to the biconditional P ↔ Q?",
        "target_fn": lambda p, q: iff(p, q),
        "options": [
            ("(P ∨ Q) ∧ ¬(P ∧ Q)", lambda p, q: (p or q) and not (p and q)),
            ("(P → Q) ∧ (Q → P)", lambda p, q: implies(p, q) and implies(q, p)),
            ("(P → Q) ∨ (Q → P)", lambda p, q: implies(p, q) or implies(q, p)),
            ("¬P ∨ Q", lambda p, q: (not p) or q),
        ],
    },
    {
        "id": "Q06",
        "prompt": "Which formula matches exclusive OR: (P ∨ Q) ∧ ¬(P ∧ Q)?",
        "target_fn": lambda p, q: (p or q) and not (p and q),
        "options": [
            ("(P ∧ ¬Q) ∨ (¬P ∧ Q)", lambda p, q: (p and not q) or ((not p) and q)),
            ("P ↔ Q", lambda p, q: iff(p, q)),
            ("(P ∨ Q) ∧ (P ∧ Q)", lambda p, q: (p or q) and (p and q)),
            ("¬(P ∨ Q)", lambda p, q: not (p or q)),
        ],
    },
    {
        "id": "Q07",
        "prompt": "Which formula is logically equivalent to ¬(P ∨ Q)?",
        "target_fn": lambda p, q: not (p or q),
        "options": [
            ("¬P ∨ ¬Q", lambda p, q: (not p) or (not q)),
            ("P → ¬Q", lambda p, q: implies(p, not q)),
            ("¬P ∧ ¬Q", lambda p, q: (not p) and (not q)),
            ("¬(P ∧ Q)", lambda p, q: not (p and q)),
        ],
    },
    {
        "id": "Q08",
        "prompt": "For (P, Q) rows (T,T), (T,F), (F,T), (F,F), which formula has truth column F, F, T, F?",
        "target_fn": lambda p, q: (not p) and q,
        "options": [
            ("P ∧ ¬Q", lambda p, q: p and (not q)),
            ("¬P → Q", lambda p, q: implies(not p, q)),
            ("Q → P", lambda p, q: implies(q, p)),
            ("¬P ∧ Q", lambda p, q: (not p) and q),
        ],
    },
    {
        "id": "Q09",
        "prompt": "Which of the following formulas is a tautology (always True)?",
        "target_fn": lambda p, q: True,
        "options": [
            ("P ∧ ¬P", lambda p, q: p and (not p)),
            ("(P → Q) ∨ (Q → P)", lambda p, q: implies(p, q) or implies(q, p)),
            ("(P → Q) ∧ (Q → P)", lambda p, q: implies(p, q) and implies(q, p)),
            ("P ∨ Q", lambda p, q: p or q),
        ],
    },
    {
        "id": "Q10",
        "prompt": "By the absorption law, which formula is logically equivalent to P ∨ (P ∧ Q)?",
        "target_fn": lambda p, q: p or (p and q),
        "options": [
            ("P", lambda p, q: p),
            ("Q", lambda p, q: q),
            ("P ∧ Q", lambda p, q: p and q),
            ("P ∨ Q", lambda p, q: p or q),
        ],
    },
]