import os
import csv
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

                    print(
                        f"PASS {question_id}: "
                        f"{len(results)} result rows"
                    )
                    passed += 1

                except Exception as error:
                    print(f"FAIL {question_id}: {error}")
                    failed += 1

    print("\nReference SQL Verification")
    print(f"Total questions: {len(questions)}")
    print(f"Passed: {passed}")
    print(f"Failed: {failed}")
    print(f"Skipped: {skipped}")

    if failed:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
