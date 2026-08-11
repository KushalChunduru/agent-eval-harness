"""Rubric-driven failure classifier: labels a failed run into one of the
eight failure_class buckets (planning_failure, tool_selection_error,
argument_error, result_misreading, recovery_failure, premature_termination,
policy_violation, budget_exhaustion).

Week 3 TODO:
  - write the fixed rubric prompt
  - run it over every failed trace in data/traces/
  - validate against data/labels/hand_labeled_100.jsonl, report Cohen's kappa
"""

FAILURE_CLASSES = [
    "planning_failure",
    "tool_selection_error",
    "argument_error",
    "result_misreading",
    "recovery_failure",
    "premature_termination",
    "policy_violation",
    "budget_exhaustion",
]


def classify(trace: dict) -> str:
    raise NotImplementedError
