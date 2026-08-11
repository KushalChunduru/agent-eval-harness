# Contributing

This project stays small on purpose (see [Scope](README.md#scope)), but
there's real, scoped work available — especially before Week 3, when the
harness is still taking shape.

## Good places to start

| Area | What's needed | Files |
|---|---|---|
| **Task suite** | Add tasks to the private `air_like_tasks` suite in new domains (each needs an expected end-state, not just a prompt) | `suites/air_like_tasks/tasks.jsonl` |
| **Suite adapters** | Wire up a new benchmark adapter (e.g. GAIA text-only subset) behind the same trace schema | `suites/` |
| **Model adapters** | Add a provider not yet in the matrix (via `litellm`) | `configs/models.yaml`, `harness/runner.py` |
| **Failure taxonomy** | Propose a missing failure class with 2-3 real trace examples that don't fit the existing 8 | `harness/graders/llm_judge.py` |
| **Router baselines** | Implement one of the five baselines in `router/baselines.py` | `router/baselines.py` |
| **Charts** | Implement one function in `analysis/figures.py` against the trace schema | `analysis/figures.py` |

Check [open issues](../../issues) — anything tagged `good first issue` is
scoped to a single file and doesn't require understanding the whole
pipeline. If you want to work on something not listed, open an issue first
so the scope's agreed before you write code.

## Ground rules

- **Grade on final state, not final text.** Any grader you write must check
  the environment's actual end-state, not the agent's self-reported summary
  — this is the harness's core integrity guarantee.
- **New failure classes need evidence.** Don't propose a bucket without
  3 real trace examples that the existing 8 classes misclassify.
- **Keep PRs small and single-purpose.** One adapter, one baseline, one
  chart — easier to review, easier to merge fast.

## Dev setup

See [Setup](README.md#setup) in the README. Run whatever you touch through
`make eval MODEL=<id> SUITE=<name>` before opening a PR — it should produce
a valid trace in `data/traces/`.

## Submitting

1. Fork, branch off `main`
2. Keep commits scoped to one change
3. Open a PR against `main` — the template will prompt for what changed and
   how you verified it
