# Agent Eval Harness + Learned Model Router

![status](https://img.shields.io/badge/status-in--development-orange)
![python](https://img.shields.io/badge/python-3.11%2B-blue)
![license](https://img.shields.io/badge/license-MIT-green)

An evaluation harness that measures agent reliability **step-by-step** across
models — not just pass/fail — then uses those measurements to train a router
that picks the cheapest model likely to succeed on a given task.

> **Status:** early scaffold. Results, charts, and the public write-up land
> here as each part of the [roadmap](#roadmap) ships — see [Issues](../../issues)
> for current progress.

## Why this exists

Pass-rate leaderboards are a commodity; nobody publishes *why* agent runs
fail or turns that signal into a routing policy. This project does three
things most agent demos don't:

- **Produces numbers, not a demo.** Every claim is a chart backed by
  published raw traces.
- **Grades on final state, not final text.** Tasks are checked against the
  actual environment end-state, never the agent's self-reported summary.
- **Classifies *why* runs fail**, not just whether they do — an
  eight-bucket failure taxonomy, validated against 100 hand-labeled traces.

## Architecture

```
 task suites            harness                  router              Agent_OS
┌───────────────┐   ┌────────────────┐   ┌──────────────────────┐   ┌───────────────┐
│ tau-bench     │   │ runner          │   │ features              │   │ observability │
│ BFCL          │──▶│ trace logger    │──▶│ P(success) per model  │──▶│ routing       │
│ air_like_tasks│   │ state grader    │   │ tau sweep             │   │ governance    │
│ (private, 30+)│   │ LLM judge       │   │ vs. 5 baselines       │   │               │
└───────────────┘   └────────────────┘   └──────────────────────┘   └───────────────┘
```

## Repo layout

| Path | Purpose |
|---|---|
| `harness/` | Runs a (model, task) pair through the agent loop, logs a structured trace, grades on final state |
| `harness/graders/` | State-based grader + rubric-driven LLM failure-taxonomy judge |
| `suites/` | Adapters for τ-bench (submodule), BFCL, and the private `air_like_tasks/` suite |
| `router/` | Baselines + the learned router trained on the harness's own trace output |
| `analysis/` | One function per deliverable chart |
| `dashboard/` | Streamlit viewer, deployed to HF Spaces |
| `configs/` | Model matrix + suite registry |
| `data/traces/` | Published raw JSONL traces (reproducibility) |

## Setup

> This repo is developed inside a Dropbox-synced folder, so the virtualenv
> is kept **outside** Dropbox — installing into a synced path corrupts pip
> mid-write when Dropbox locks files during sync.

```bash
git clone --recurse-submodules https://github.com/KushalChunduru/agent-eval-harness.git
cd agent-eval-harness

python -m venv "$HOME/venvs/agent-eval-harness"
source "$HOME/venvs/agent-eval-harness/Scripts/activate"   # Windows Git Bash
pip install -r requirements.txt

# UTF-8 mode works around tau-bench's setup.py reading README.md with
# Windows' cp1252 default encoding
PYTHONUTF8=1 pip install -e ./suites/tau_bench
```

## Reproduction

```bash
make eval MODEL=gpt-4o-mini SUITE=tau_bench_retail
make judge
make router
make dashboard
```

## Roadmap

- [x] Repo scaffold + τ-bench installed as a submodule
- [ ] Trace schema + 2 models wired end-to-end (Week 1)
- [ ] Private 30–50 task suite, state-based grading, cost/latency tracking (Week 2)
- [ ] Failure taxonomy + LLM judge, validated against 100 hand labels; full model matrix (Week 3)
- [ ] Five baselines implemented (Week 4)
- [ ] Learned router trained, held-out-domain evaluated (Week 5)
- [ ] Folded into Agent_OS; dashboard live; public write-up (Week 6)

## Scope

**In scope:** step-level instrumentation, a failure taxonomy, cost/latency
tracking, a learned router, a public report with reproducible charts.

**Explicitly out of scope:** building a new agent framework, beating SOTA
on anything, supporting every model provider, a custom web UI beyond
Streamlit.

## License

[MIT](LICENSE)
