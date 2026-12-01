# @Author: Ibrahim Bashir
# @Date: 1 December 2026
# @Version: 1.0.0
# This script runs a paired evaluation of presentation sensitivity (Satla & Nagaraj, 2026) using a deterministic truth-table oracle and a local Ollama model.

import json
import re
import urllib.error
import urllib.request

from questions import QUESTIONS
from truth_table import (
    find_correct_option_index,
    format_truth_vector,
    get_truth_vector,
)

OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL_NAME = "llama3.1:8b"

# Two label schemes with identical wording and order—only the labels change
ORIGINAL_LABELS = ["A", "B", "C", "D"]
RELABELLED_LABELS = ["Option 1", "Option 2", "Option 3", "Option 4"]


def build_prompt(question_text: str, option_texts: list[str], labels: list[str]) -> str:
    # Formats a multiple-choice question using the given option labels.
    lines = [
        "You are a logic tutor. Choose the single logically valid option.",
        f"Reply with ONLY the exact option label ({', '.join(labels)}) and nothing else.",
        "",
        f"Question: {question_text}",
    ]
    for label, text in zip(labels, option_texts):
        lines.append(f"{label}: {text}")
    lines.append("\nAnswer:")
    return "\n".join(lines)


def query_ollama(prompt: str) -> str:
    # Sends a prompt to the local Ollama server over HTTP. A 'JSON payload' is simply a structured dictionary formatted as text so the local server knows which model and prompt to run.
    
    payload = {
        "model": MODEL_NAME,
        "prompt": prompt,
        "stream": False,
        # Low temperature keeps sampling focused while allowing natural tie-breaking drift
        "options": {"temperature": 0.2},
    }

    data = json.dumps(payload).encode("utf-8")
    request = urllib.request.Request(
        OLLAMA_URL,
        data=data,
        headers={"Content-Type": "application/json"},
        method="POST",
    )

    try:
        with urllib.request.urlopen(request, timeout=60) as response:
            body = json.loads(response.read().decode("utf-8"))
            return body.get("response", "").strip()
    except urllib.error.URLError as exc:
        raise RuntimeError(
            "Could not connect to Ollama at http://localhost:11434. "
            "Start Ollama with `ollama serve` and confirm `llama3.1:8b` is installed."
        ) from exc


def parse_choice_index(raw_reply: str, labels: list[str]) -> int | None:
    # Maps the model's text reply back to option position 0, 1, 2, or 3 so we can compare the chosen proposition across different label schemes.
    
    cleaned = raw_reply.strip()

    # 1. Exact label match (case-insensitive)
    for idx, label in enumerate(labels):
        if cleaned.lower() == label.lower():
            return idx

    # 2. Label at the start of the reply (e.g., "B: ¬P ∨ ¬Q")
    for idx, label in enumerate(labels):
        pattern = rf"^\s*{re.escape(label)}(?:\b|:|\)|\.|\s)"
        if re.match(pattern, cleaned, flags=re.IGNORECASE):
            return idx

    return None


def classify_transition(was_correct: bool, is_correct: bool, changed: bool) -> str:
    """Categorizes how an answer moved between two runs (mirroring Satla & Nagaraj)."""
    if not changed:
        return "Unchanged (Right)" if is_correct else "Unchanged (Wrong)"
    if was_correct and not is_correct:
        return "FLIP: Right -> Wrong"
    if not was_correct and is_correct:
        return "FLIP: Wrong -> Right"
    return "FLIP: Wrong -> Different Wrong"


def main() -> None:
    print("=== Step 1: Verifying Answer Keys with Truth-Table Oracle ===")
    verified_questions = []
    for q in QUESTIONS:
        option_texts = [opt[0] for opt in q["options"]]
        option_fns = [opt[1] for opt in q["options"]]

        # Compute exact ground-truth option index from truth tables
        correct_idx = find_correct_option_index(q["target_fn"], option_fns)
        truth_vec = format_truth_vector(get_truth_vector(q["target_fn"]))

        verified_questions.append(
            {
                "id": q["id"],
                "prompt": q["prompt"],
                "option_texts": option_texts,
                "correct_idx": correct_idx,
                "truth_vec": truth_vec,
            }
        )
        print(
            f"{q['id']}: Truth Vector [{truth_vec}] -> "
            f"Valid Proposition: {option_texts[correct_idx]}"
        )

    print(f"\n=== Step 2: Running 3 Paired Passes on {MODEL_NAME} ===")
    results = []

    for item in verified_questions:
        # Pass 1: Original labels (A, B, C, D)
        p1_prompt = build_prompt(item["prompt"], item["option_texts"], ORIGINAL_LABELS)
        p1_idx = parse_choice_index(query_ollama(p1_prompt), ORIGINAL_LABELS)

        # Pass 2: Exact same prompt repeated unchanged (measures baseline drift)
        p2_idx = parse_choice_index(query_ollama(p1_prompt), ORIGINAL_LABELS)

        # Pass 3: Renamed labels (Option 1..4), identical wording & order
        p3_prompt = build_prompt(item["prompt"], item["option_texts"], RELABELLED_LABELS)
        p3_idx = parse_choice_index(query_ollama(p3_prompt), RELABELLED_LABELS)

        results.append(
            {
                "id": item["id"],
                "option_texts": item["option_texts"],
                "correct_idx": item["correct_idx"],
                "p1_idx": p1_idx,
                "p2_idx": p2_idx,
                "p3_idx": p3_idx,
            }
        )
        print(f"Completed {item['id']}...")

    # Calculate headline scores
    total = len(results)
    p1_score = sum(r["p1_idx"] == r["correct_idx"] for r in results)
    p2_score = sum(r["p2_idx"] == r["correct_idx"] for r in results)
    p3_score = sum(r["p3_idx"] == r["correct_idx"] for r in results)

    # Calculate question-level flips
    unchanged_rerun_flips = sum(r["p1_idx"] != r["p2_idx"] for r in results)
    relabel_flips = sum(r["p1_idx"] != r["p3_idx"] for r in results)

    print("\n=== Step 3: Summary Report ===")
    print(f"Pass 1 Score (Original A-D):          {p1_score}/{total}")
    print(f"Pass 2 Score (Unchanged Rerun A-D):   {p2_score}/{total}")
    print(f"Pass 3 Score (Relabelled Option 1-4): {p3_score}/{total}")
    print("-" * 52)
    print(f"Answers changed on unchanged rerun:   {unchanged_rerun_flips}/{total}")
    print(f"Answers changed after relabelling:    {relabel_flips}/{total}")

    print("\n=== Step 4: Question-by-Question Inspection ===")
    for r in results:
        c_idx = r["correct_idx"]
        p1_ok = r["p1_idx"] == c_idx
        p3_ok = r["p3_idx"] == c_idx
        relabel_changed = r["p1_idx"] != r["p3_idx"]
        rerun_changed = r["p1_idx"] != r["p2_idx"]

        status = classify_transition(p1_ok, p3_ok, relabel_changed)
        p1_prop = r["option_texts"][r["p1_idx"]] if r["p1_idx"] is not None else "INVALID"
        p3_prop = r["option_texts"][r["p3_idx"]] if r["p3_idx"] is not None else "INVALID"

        print(
            f"{r['id']} | {status:<28} | "
            f"Pass1: {p1_prop:<22} | Pass3: {p3_prop:<22} | "
            f"Rerun Drift: {'Yes' if rerun_changed else 'No'}"
        )


if __name__ == "__main__":
    main()
    input("\nPress Enter to exit...")