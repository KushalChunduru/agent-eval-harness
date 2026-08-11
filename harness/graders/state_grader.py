"""Compares final environment state to a task's expected end-state.

Grade on final state, not final text: never text-match the agent's own
summary of what it did. Week 2 TODO: implement per-suite state diffing
(tau-bench exposes env state; air_like_tasks compares a file manifest).
"""


def grade(actual_state: dict, expected_state: dict) -> bool:
    raise NotImplementedError
