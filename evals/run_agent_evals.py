import csv
import sys
import time
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from app.agent import run_agent

tasks_file = ROOT / "evals" / "agent_tasks.csv"
results_file = ROOT / "evals" / "results" / "m6.csv"

fields = [
    "task_id",
    "attempt",
    "goal",
    "expected_status",
    "actual_status",
    "status_match",
    "run_id",
    "response_time",
    "input_tokens",
    "output_tokens",
    "cost_usd",
    "proposal",
    "trace",
    "manual_grade",
    "failure_category",
    "notes"
]

with tasks_file.open(newline="") as f:
    tasks = list(csv.DictReader(f))

with results_file.open("w", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=fields)
    writer.writeheader()

    for task in tasks:
        for attempt in range(1, 3):
            print(
                f"\nRunning {task['task_id']} "
                f"attempt {attempt}/2",
                flush=True
            )

            started = time.monotonic()
            result = run_agent(task["goal"])
            elapsed = time.monotonic() - started

            status = result.get("status", "unknown")
            matched = status == task["expected_status"]

            writer.writerow({
                "task_id": task["task_id"],
                "attempt": attempt,
                "goal": task["goal"],
                "expected_status": task["expected_status"],
                "actual_status": status,
                "status_match": matched,
                "run_id": result.get("run_id"),
                "response_time": round(elapsed, 2),
                "input_tokens": result.get("input_tokens", 0),
                "output_tokens": result.get("output_tokens", 0),
                "cost_usd": result.get("cost", 0),
                "proposal": json.dumps(
                    result.get("proposal"), default=str
                ),
                "trace": json.dumps(
                    result.get("trace"), default=str
                ),
                "manual_grade": "",
                "failure_category": "",
                "notes": ""
            })

            f.flush()

            print("Status:", status)
            print("Expected:", task["expected_status"])
            print("Status match:", matched)
            print("Run ID:", result.get("run_id"))
            print("Time:", round(elapsed, 2), "seconds")
            print("Estimated cost:", result.get("cost", 0))

            time.sleep(15)

print("\nEvaluation complete.")
print("Results saved to:", results_file)
