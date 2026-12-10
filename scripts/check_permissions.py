import os

import psycopg
from dotenv import load_dotenv

load_dotenv()

DATABASE_URL = os.getenv("APP_DATABASE_URL")


def main():
    if not DATABASE_URL:
        raise RuntimeError("APP_DATABASE_URL is not configured.")

    failures = 0

    with psycopg.connect(DATABASE_URL) as conn:
        with conn.cursor() as cur:

            cur.execute("SELECT current_user;")
            user = cur.fetchone()[0]

            print(f"Connected as: {user}")

            if user != "app_reader":
                raise RuntimeError("Expected app_reader role.")

            cur.execute("SELECT COUNT(*) FROM public.matches;")
            print(f"PASS SELECT matches: {cur.fetchone()[0]} rows")

            cur.execute("SELECT COUNT(*) FROM public.sync_runs;")
            print(f"PASS SELECT sync_runs: {cur.fetchone()[0]} rows")

            conn.rollback()

            tests = [
                (
                    "DELETE",
                    "DELETE FROM public.matches WHERE FALSE;"
                ),
                (
                    "INSERT",
                    "INSERT INTO public.matches (match_id) "
                    "SELECT match_id FROM public.matches WHERE FALSE;"
                )
            ]

            for name, sql in tests:
                print(f"\nTesting {name}:")
                print(sql)

                try:
                    cur.execute(sql)
                    print(f"FAIL {name}: Operation was permitted.")
                    failures += 1

                except psycopg.errors.InsufficientPrivilege as error:
                    print(f"PASS {name}: Permission denied.")
                    print(error)

                except Exception as error:
                    print(f"FAIL {name}: Unexpected error: {error}")
                    failures += 1

                finally:
                    conn.rollback()

    if failures:
        raise SystemExit(1)

    print("\nAll permission tests passed.")


if __name__ == "__main__":
    main()
