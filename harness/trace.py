"""TraceWriter: appends one structured JSON line per run to data/traces/*.jsonl.

Schema (see report/plan): run_id, task_id, model, suite, repeat_idx, steps[],
outcome, failure_class, total_cost_usd, total_latency_ms, n_steps.
"""
import json
from pathlib import Path


class TraceWriter:
    def __init__(self, out_path: Path):
        self.out_path = Path(out_path)
        self.out_path.parent.mkdir(parents=True, exist_ok=True)

    def write(self, run_record: dict) -> None:
        with open(self.out_path, "a", encoding="utf-8") as f:
            f.write(json.dumps(run_record) + "\n")
