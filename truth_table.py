# @Author: Ibrahim Bashir
# @Date: 1 December 2026
# @Version: 1.0.0
# This script builds truth tables for propositional logic formulas over (P, Q) and verifies logical equivalence between a question and its options.

import itertools


def implies(p: bool, q: bool) -> bool: # Logical implication (P -> Q): False only when P is True and Q is False.
    return (not p) or q


def iff(p: bool, q: bool) -> bool: # Logical biconditional (P <-> Q): True when P and Q have the same truth value.
    return p == q


def get_truth_vector(formula_fn) -> tuple[bool, ...]: # Evaluates a logic formula across all 4 rows of a 2-variable truth table: (T,T), (T,F), (F,T), (F,F).

# A 'truth vector' is simply the ordered column of True/False results produced down the final column of a truth table.
    
    # Generate all 4 combinations of True and False for P and Q
    rows = list(itertools.product([True, False], repeat=2))

    # Run the formula on each (P, Q) row and return the column of outputs
    return tuple(bool(formula_fn(p, q)) for p, q in rows)


def find_correct_option_index(target_fn, option_fns: list) -> int: # Finds which option (index 0, 1, 2, or 3) has the exact same truth table as the target formula. Raises an error if 0 or more than 1 option matches.

    target_vector = get_truth_vector(target_fn)

    # Check every option's truth table against the target truth table
    matching_indices = [
        idx
        for idx, opt_fn in enumerate(option_fns)
        if get_truth_vector(opt_fn) == target_vector
    ]

    # Stop immediately if a question is malformed (no valid answer or duplicate answers)
    if len(matching_indices) != 1:
        raise ValueError(
            f"Expected exactly 1 valid option, but found {len(matching_indices)}."
        )

    return matching_indices[0]


def format_truth_vector(vector: tuple[bool, ...]) -> str:
    # Formats (True, False, True, True) into a readable string like 'T F T T'.
    return " ".join("T" if val else "F" for val in vector)