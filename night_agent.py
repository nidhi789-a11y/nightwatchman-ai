import json
import os
import subprocess
import sys
import time
from datetime import datetime

STATE_FILE = "state.json"
LOG_FILE = "night.log"
INTERVAL_SECONDS = 1800  # 30 minute
TOTAL_SECONDS = 6 * 60 * 60 + 600  # 6 ghante se thoda zyada

def log(msg):
    line = f"[{datetime.now().isoformat(timespec='seconds')}] {msg}"
    print(line, flush=True)
    with open(LOG_FILE, "a", encoding="utf-8") as f:
        f.write(line + "\n")

def load_state():
    if os.path.exists(STATE_FILE):
        with open(STATE_FILE, encoding="utf-8") as f:
            return json.load(f)
    return {"completed_cycles": 0, "started_at": datetime.now().isoformat(timespec="seconds")}

def save_state(state):
    with open(STATE_FILE, "w", encoding="utf-8") as f:
        json.dump(state, f, indent=2)

def main():
    state = load_state()
    start = time.time()
    log(f"Agent started. Resuming after {state['completed_cycles']} completed cycles.")

    while time.time() - start < TOTAL_SECONDS:
        cycle = state["completed_cycles"] + 1
        log(f"Cycle {cycle} started: checking SonarQube issues")
        try:
            result = subprocess.run(
                [sys.executable, "main.py"],
                capture_output=True, text=True, timeout=600, encoding="utf-8", errors="replace", env={**os.environ, "PYTHONUTF8": "1"},
            )
            if result.returncode == 0:
                state["completed_cycles"] = cycle
                state["last_success"] = datetime.now().isoformat(timespec="seconds")
                save_state(state)
                log(f"Cycle {cycle} done. {result.stdout.strip()}")
            else:
                log(f"Cycle {cycle} failed: {result.stderr.strip()[-300:]}")
        except Exception as e:
            log(f"Cycle {cycle} crashed: {e}. Will retry next cycle, completed work is safe in state.json")

        log(f"Sleeping {INTERVAL_SECONDS} seconds")
        time.sleep(INTERVAL_SECONDS)

    log(f"Agent finished. Total completed cycles: {state['completed_cycles']}")

if __name__ == "__main__":
    main()