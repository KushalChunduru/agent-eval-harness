"""Wraps suites/tau_bench (git submodule of sierra-research/tau-bench) so
harness/runner.py can drive it like any other suite.

Week 1 TODO: call into tau_bench.run(...) / its env classes for the retail
and airline domains, translate its trajectory format into our trace schema.
"""


def load_tasks(domain: str):
    raise NotImplementedError
