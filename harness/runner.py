"""Drives one (model, task) run through the agent loop and writes a trace.

Usage: python -m harness.runner --model <model_id> --suite <suite_name>

Week 1 TODO:
  - load configs/models.yaml + configs/suites.yaml
  - dispatch to the right suite adapter (suites/tau_bench_adapter.py etc.)
  - call the model via litellm, log each step through harness.trace.TraceWriter
  - grade final state via harness/graders/state_grader.py
"""
import argparse


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--model", required=True)
    parser.add_argument("--suite", required=True)
    args = parser.parse_args()
    raise NotImplementedError(
        f"runner not yet implemented for model={args.model} suite={args.suite}"
    )


if __name__ == "__main__":
    main()
