import os
import psycopg
from dotenv import load_dotenv

load_dotenv()

with psycopg.connect(
    os.environ["APP_DATABASE_URL"],
    connect_timeout=15
) as conn:
    with conn.cursor() as cur:

        cur.execute("""
            SELECT MAX(finished_at)
            FROM public.sync_runs
            WHERE status = 'success'
        """)

        last_success = cur.fetchone()[0]

        print("OpenDota Database Status")
        print("------------------------")
        print("Last successful sync:", last_success)

        cur.execute("""
            SELECT
                COUNT(*),
                COALESCE(SUM(records_fetched), 0),
                COALESCE(SUM(records_inserted), 0),
                COALESCE(SUM(records_updated), 0)
            FROM public.sync_runs
            WHERE status = 'success'
              AND finished_at >= NOW() - INTERVAL '7 days'
        """)

        runs, fetched, inserted, updated = cur.fetchone()

        print("\nLast 7 days:")
        print("Successful runs:", runs)
        print("Records fetched:", fetched)
        print("Records inserted:", inserted)
        print("Records updated:", updated)

        cur.execute("""
            SELECT COUNT(*)
            FROM public.sync_runs
            WHERE status IN ('failed', 'partial')
              AND started_at >= NOW() - INTERVAL '7 days'
        """)

        print("Failed or partial runs:", cur.fetchone()[0])
