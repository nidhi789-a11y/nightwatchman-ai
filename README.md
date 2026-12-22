# 🌙 Nightwatchman AI

An unattended overnight code-quality guard that fetches open issues from SonarQube (SonarCloud), explains them in simple Hinglish with fix examples using Gemini AI, and writes a morning report to `report.md`.

## Stack & Architecture

- **Built with:** Tirion
- **Run on:** Omega (`omega-agent/` workspace and `night_agent.py` unattended loop)
- **Checked with:** SonarQube (SonarCloud API for `nidhi789-a11y_nightwatchman-ai`)
- **AI Explainer:** Google Gemini (`gemini-3.5-flash-lite`)
- **CI Integration:** GitHub Actions (`.github/workflows/nightwatchman.yml`)

## Unattended 6+ Hour Run

`night_agent.py` runs `main.py` on a 30-minute interval (`INTERVAL_SECONDS = 1800`) for over 6 hours (`TOTAL_SECONDS = 22200`, i.e., 6 hours 10 minutes).

Recorded unattended run from `night.log` and `state.json`:
- **Started:** `2026-12-21T18:16:01`
- **Finished:** `2026-12-22T00:55:44` (~6 hours 39 minutes elapsed)
- **Completed cycles:** `13` (last success at `2026-12-22T00:25:44`)

## Logs & Crash Recovery

- **Logs in `night.log`:** Every agent start, cycle start, `main.py` output or error, sleep interval, and completion summary is appended with ISO timestamps to `night.log`.
- **Crash recovery via `state.json`:** `night_agent.py` saves `completed_cycles`, `started_at`, and `last_success` to `state.json` only after `main.py` exits with return code `0`.
  - If the agent restarts or recovers from a crash/failure, `load_state()` reads `state.json` and resumes at `completed_cycles + 1` so already-completed cycles are not repeated.
  - Failed or timed-out cycles (600s subprocess timeout) are logged to `night.log` without incrementing `completed_cycles`, and retried on the next cycle.
  - `main.py` also retries transient Gemini errors (`429`, `500`, `502`, `503`, `504`, and network exceptions) with exponential backoff.

## How to Run

### Prerequisites
- Python 3.12+
- `requests` package:
  ```bash
  pip install --only-binary=:all: requests==2.32.3
  ```
- A Gemini API key in `.env` (`GEMINI_API_KEY=your_key`) or as the `GEMINI_API_KEY` environment variable.

### Commands
- **Run a single check and generate `report.md`:**
  ```bash
  python main.py
  ```
- **Run the 6+ hour unattended loop (logs to `night.log`, state in `state.json`):**
  ```bash
  python night_agent.py
  ```
- **Fetch raw SonarCloud issues only:**
  ```bash
  python fetcher.py
  ```
- **GitHub Actions:** Pushes and manual `workflow_dispatch` triggers run `python main.py` and commit the updated `report.md`.

## What the Morning Report (`report.md`) Contains

Each morning report in `report.md` includes:
1. **Run & Tooling Summary:** Built with Tirion, run on Omega, checked with SonarQube (SonarCloud), links to `night.log` and `state.json`, and unattended cycle progress (when `state.json` is present).
2. **Issue Counts:** Total open issues returned by SonarCloud and how many were explained (capped at 2 per cycle to conserve API quota).
3. **Issue Breakdowns:** For each explained issue:
   - Component, line number, SonarCloud message, severity, and type
   - A 3-part Hinglish explanation: what the issue is (*Galti kya hai*), why it matters (*Kyun buri hai*), and how to fix it with before/after code examples (*Theek kaise hogi*) — or the exact API error if Gemini was unavailable.

## Note on Secrets

API keys are never committed to the repository. They are loaded from `.env` locally or from GitHub Secrets (`GEMINI_API_KEY`) in CI.