# Agent Eval Harness + Learned Model Router

Scaffold for the project. See `report/` for the write-up once results exist.

## Setup

This repo lives inside a Dropbox-synced folder, so the virtualenv is kept
**outside** Dropbox to avoid pip/OSError file-lock failures during install
(Dropbox syncing files mid-write corrupts the venv otherwise):

```bash
python -m venv "$HOME/venvs/agent-eval-harness"
source "$HOME/venvs/agent-eval-harness/Scripts/activate"   # Windows Git Bash
pip install -r requirements.txt
PYTHONUTF8=1 pip install -e ./suites/tau_bench   # UTF-8 mode works around
                                                   # tau-bench's setup.py
                                                   # reading README.md with
                                                   # Windows' cp1252 default
```

τ-bench is vendored as a git submodule at `suites/tau_bench`. After cloning
this repo elsewhere:

```bash
git submodule update --init --recursive
```

## Layout

See the implementation plan for the full repo map and week-by-week build
order. Short version: `harness/` runs tasks and writes traces,
`suites/` adapts each task source (tau-bench, BFCL, the private
`air_like_tasks/` suite) to a common interface, `router/` trains the
learned router on the harness's own trace output, `analysis/` turns traces
into the deliverable charts, `dashboard/` is the Streamlit viewer.

## Reproduction

```bash
make eval MODEL=gpt-4o-mini SUITE=tau_bench_retail
make judge
make router
make dashboard
```
