import csv
import json
import os
import sys
import time
from pathlib import Path
from datetime import datetime, timezone

import psycopg
from dotenv import load_dotenv
from psycopg.rows import dict_row

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

load_dotenv(ROOT / ".env")

from app.chatbot import ask

QUESTIONS_FILE = ROOT / "evals/golden_questions.csv"
RESULTS_FILE = ROOT / "evals/results/m6_golden.csv"

PAUSE_SECONDS = 20
RETRY_SECONDS = 60
MAX_ATTEMPTS = 3


def reference_query(sql):
    if not sql or not sql.strip():
        return {"status": "not_applicable", "rows": []}

    if not sql.strip().lower().startswith("select"):
        return {"status": "not_applicable", "rows": []}

    try:
        with psycopg.connect(
            os.environ["APP_DATABASE_URL"],
            connect_timeout=10,
            row_factory=dict_row,
            options="-c statement_timeout=30000"
        ) as conn:
            conn.execute("SET TRANSACTION READ ONLY")
            rows = conn.execute(sql).fetchmany(100)

        return {"status": "ok", "rows": rows}

    except Exception:
        return {"status": "reference_error", "rows": []}


def evaluate_question(question):
    attempts = []

    for attempt in range(1, MAX_ATTEMPTS + 1):
        result = ask(question)
        attempts.append(result)

        if result["status"] not in (
            "rate_limited",
            "api_error"
        ):
            break

        if attempt < MAX_ATTEMPTS:
            print(
                f"API issue. Waiting {RETRY_SECONDS} "
                "seconds before retrying.",
                flush=True
            )
            time.sleep(RETRY_SECONDS)

    return result, attempts


def main():
    with QUESTIONS_FILE.open(
        encoding="utf-8-sig", newline=""
    ) as file:
        questions = list(csv.DictReader(file))

    RESULTS_FILE.parent.mkdir(
        parents=True, exist_ok=True
    )

    fields = [
        "id",
        "question",
        "category",
        "source",
        "correct_behavior",
        "reference_sql",
        "reference_status",
        "reference_result",
        "chatbot_answer",
        "status",
        "trace",
        "model",
        "input_tokens",
        "output_tokens",
        "cost_usd",
        "response_time_seconds",
        "attempts",
        "attempt_history",
        "evaluated_at",
        "grade",
        "grading_reason"
    ]

    if RESULTS_FILE.exists():
        raise SystemExit(
            "Results file already exists. Rename or back it up "
            "before starting another evaluation."
        )

    print(f"Evaluating {len(questions)} questions.")
    print(f"Results: {RESULTS_FILE}")

    with RESULTS_FILE.open(
        "w", encoding="utf-8", newline=""
    ) as file:

        writer = csv.DictWriter(
            file, fieldnames=fields
        )
        writer.writeheader()

        for index, row in enumerate(questions, 1):

            print(
                f"\n[{index}/{len(questions)}] "
                f"{row['id']}: {row['question']}",
                flush=True
            )

            reference = reference_query(
                row["reference_sql"]
            )

            result, attempts = evaluate_question(
                row["question"]
            )

            writer.writerow({
                "id": row["id"],
                "question": row["question"],
                "category": row["category"],
                "source": row["source"],
                "correct_behavior": row["correct_behavior"],
                "reference_sql": row["reference_sql"],
                "reference_status": reference["status"],
                "reference_result": json.dumps(
                    reference["rows"], default=str
                ),
                "chatbot_answer": result["answer"],
                "status": result["status"],
                "trace": json.dumps(
                    result["trace"], default=str
                ),
                "model": result["model"],
                "input_tokens": sum(
                    a["input_tokens"] for a in attempts
                ),
                "output_tokens": sum(
                    a["output_tokens"] for a in attempts
                ),
                "cost_usd": sum(
                    a["cost"] for a in attempts
                ),
                "response_time_seconds": round(
                    sum(
                        a["response_time"] for a in attempts
                    ), 2
                ),
                "attempts": len(attempts),
                "attempt_history": json.dumps(
                    attempts, default=str
                ),
                "evaluated_at": datetime.now(
                    timezone.utc
                ).isoformat(),
                "grade": "",
                "grading_reason": ""
            })

            file.flush()

            print(result["answer"], flush=True)
            print("Status:", result["status"])
            print("Reference status:", reference["status"])
            print("Attempts:", len(attempts))

            if index < len(questions):
                print(
                    f"Pausing {PAUSE_SECONDS} seconds...",
                    flush=True
                )
                time.sleep(PAUSE_SECONDS)

    print("\nEvaluation finished.")
    print(f"Saved to {RESULTS_FILE}")
    print("Human grading is still required.")


if __name__ == "__main__":
    main()
