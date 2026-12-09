import os
import csv
import json
from datetime import datetime, timezone
from pathlib import Path

import psycopg
from dotenv import load_dotenv

load_dotenv()

DATABASE_URL = os.getenv("APP_DATABASE_URL")
CSV_PATH = Path(__file__).resolve().parent / "golden_questions.csv"


def main():
    if not DATABASE_URL:
        raise RuntimeError("APP_DATABASE_URL is not configured.")

    passed = 0
    failed = 0
    skipped = 0
    answers = {}

    with CSV_PATH.open(encoding="utf-8", newline="") as file:
        questions = list(csv.DictReader(file))

    with psycopg.connect(DATABASE_URL, autocommit=True) as conn:
        with conn.cursor() as cur:
            cur.execute("SELECT current_user;")
            user = cur.fetchone()[0]

            print(f"Connected as: {user}")

            if user != "app_reader":
                raise RuntimeError("Expected app_reader database role.")

            cur.execute("SET default_transaction_read_only = on;")
            cur.execute("SET statement_timeout = '30s';")

            for question in questions:
                question_id = question["id"]
                sql = question["reference_sql"].strip()

                if not sql:
                    print(f"SKIP {question_id}: Behavior-only question")
                    skipped += 1
                    continue

                try:
                    cur.execute(sql)
                    results = cur.fetchall()

                    if not results:
                        raise ValueError("Query returned zero rows.")

                    if all(
                        all(value is None for value in row)
                        for row in results
                    ):
                        raise ValueError("Query returned only NULL values.")

                    answers[question_id] = results

                    print(f"PASS {question_id}: {len(results)} rows")
                    print(json.dumps(results, default=str))

                    passed += 1

                except Exception as error:
                    print(f"FAIL {question_id}: {error}")
                    failed += 1

    report = {
        "checked_at": datetime.now(timezone.utc).isoformat(),
        "database_user": user,
        "total_questions": len(questions),
        "passed": passed,
        "failed": failed,
        "skipped": skipped,
        "answers": answers
    }

    output = CSV_PATH.parent / "reference_results.json"

    with output.open("w", encoding="utf-8") as file:
        json.dump(report, file, indent=2, default=str)

    print("\nReference SQL Verification")
    print(f"Total questions: {len(questions)}")
    print(f"Passed: {passed}")
    print(f"Failed: {failed}")
    print(f"Skipped: {skipped}")
    print(f"Results saved to: {output.name}")

    if failed:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
