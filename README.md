<div align="center">

# Agent Eval Harness + Learned Model Router

**Measures *why* agents fail, step by step — then routes to the cheapest model likely to succeed.**

![status](https://img.shields.io/badge/status-in--development-orange)
![python](https://img.shields.io/badge/python-3.11%2B-blue)
![license](https://img.shields.io/badge/license-MIT-green)
![last commit](https://img.shields.io/github/last-commit/KushalChunduru/agent-eval-harness)
![issues](https://img.shields.io/github/issues/KushalChunduru/agent-eval-harness)
![good first issues](https://img.shields.io/github/issues/KushalChunduru/agent-eval-harness/good%20first%20issue?label=good%20first%20issues&color=7057ff)
![PRs welcome](https://img.shields.io/badge/PRs-welcome-brightgreen)

</div>

> **Status:** early scaffold. Results, charts, and the public write-up land
> here as each part of the [roadmap](#roadmap) ships — see [Issues](../../issues)
> for current progress.

## Contents

- [Why this exists](#why-this-exists)
- [Architecture](#architecture)
- [Failure taxonomy](#failure-taxonomy)
- [Model matrix](#model-matrix)
- [Repo layout](#repo-layout)
- [Setup](#setup)
- [Reproduction](#reproduction)
- [Roadmap](#roadmap)
- [Scope](#scope)
- [Contributing](#contributing)
- [Acknowledgments](#acknowledgments)
- [License](#license)

## Why this exists

Pass-rate leaderboards are a commodity; nobody publishes *why* agent runs
fail or turns that signal into a routing policy. This project does three
things most agent demos don't:

| | |
|---|---|
| **Produces numbers, not a demo** | Every claim is a chart backed by published raw traces (`data/traces/*.jsonl`) |
| **Grades on final state, not final text** | Tasks are checked against the actual environment end-state, never the agent's self-reported summary |
| **Classifies *why* runs fail** | Not just whether they do — an eight-bucket failure taxonomy, validated against 100 hand-labeled traces (Cohen's κ reported, not assumed) |

## Architecture

```mermaid
flowchart LR
    subgraph S["Task suites"]
        S1["τ-bench<br/>retail + airline"]
        S2["BFCL<br/>function calling"]
        S3["air_like_tasks<br/>private, 30-50"]
    end

    subgraph H["Harness"]
        H1["runner"] --> H2["trace logger"]
        H2 --> H3["state grader"]
        H3 --> H4["LLM judge<br/>(κ-validated)"]
    end

    subgraph R["Router"]
        R1["features"] --> R2["P(success) per model"]
        R2 --> R3["τ sweep vs.<br/>5 baselines"]
    end

    subgraph A["Agent_OS"]
        A1["observability"]
        A2["routing"]
        A3["governance"]
    end

    S --> H --> R --> A

    style S fill:#1d2e29,stroke:#5fbfa0,color:#e7e9e6
    style H fill:#1b1f22,stroke:#828c87,color:#e7e9e6
    style R fill:#1d2e29,stroke:#5fbfa0,color:#e7e9e6
    style A fill:#1b1f22,stroke:#828c87,color:#e7e9e6
```

Every arrow is a real artifact, not an aspiration: suites emit tasks →
the harness emits `data/traces/*.jsonl` → the router trains on those
traces → Agent_OS gets a measured routing policy instead of a described one.

## Failure taxonomy

Every failed run is classified into exactly one bucket by a rubric-driven
LLM judge, validated against hand labels:

| Class | Meaning |
|---|---|
| `planning_failure` | Never attempted a necessary step |
| `tool_selection_error` | Called the wrong tool for the sub-goal |
| `argument_error` | Right tool, malformed or wrong arguments |
| `result_misreading` | Tool returned correctly, agent misread it |
| `recovery_failure` | Hit an error and failed to adapt |
| `premature_termination` | Declared success before the goal state was reached |
| `policy_violation` | Completed the task but broke a stated constraint |
| `budget_exhaustion` | Hit the step or token ceiling |

## Model matrix

Evaluated across the cost range so the router has a real cheap/expensive
tradeoff to learn, not a single tier:

| Tier | Models | Access |
|---|---|---|
| Frontier | GPT-4o, Claude Sonnet | Paid API |
| Mid | GPT-4o-mini, Claude Haiku | Paid API |
| Small / local | Llama-3.1-8B, Qwen2.5-7B | Ollama, free |

Full pricing table: [`configs/models.yaml`](configs/models.yaml).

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

## Contributing

The pipeline is deliberately small (see [Scope](#scope)) but far from
finished — most of `router/` and `analysis/` is still open TODOs behind
real, typed function signatures. That makes it a good repo to contribute a
single well-scoped piece to without needing to understand the whole system.

| Want to... | Start here |
|---|---|
| Add a task to the private suite | [`suites/air_like_tasks/`](suites/air_like_tasks) |
| Wire up a new model or provider | [`configs/models.yaml`](configs/models.yaml) |
| Implement a router baseline | [`router/baselines.py`](router/baselines.py) |
| Build a deliverable chart | [`analysis/figures.py`](analysis/figures.py) |
| Propose a missing failure class | needs 2-3 real trace examples — see [CONTRIBUTING.md](CONTRIBUTING.md) |

Full guide, ground rules, and PR process: **[CONTRIBUTING.md](CONTRIBUTING.md)**.
Issues tagged [`good first issue`](../../issues?q=is%3Aopen+is%3Aissue+label%3A%22good+first+issue%22)
are scoped to a single file.

## Acknowledgments

- [τ-bench](https://github.com/sierra-research/tau-bench) (Sierra Research) — primary task suite, vendored as a submodule at `suites/tau_bench`
- [BFCL](https://github.com/ShishirPatil/gorilla/tree/main/berkeley-function-call-leaderboard) (Gorilla / Berkeley) — secondary function-calling signal

## License

[MIT](LICENSE) © 2026 Kushal Krishna Chunduru

---

<div align="center">

Built by [Kushal Krishna Chunduru](https://github.com/KushalChunduru) · feedback and issues welcome

</div>
