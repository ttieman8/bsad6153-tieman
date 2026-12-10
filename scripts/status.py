import os
import psycopg
from dotenv import load_dotenv

load_dotenv()

with psycopg.connect(
    os.environ["APP_DATABASE_URL"],
    connect_timeout=15
) as conn:
    with conn.cursor() as cur:

        cur.execute("SET TRANSACTION READ ONLY;")

        print("OpenDota Database Status")
        print("------------------------")

        cur.execute("""
            SELECT MAX(finished_at)
            FROM public.sync_runs
            WHERE status = 'success'
        """)

        last_success = cur.fetchone()[0]
        print("Last successful sync:", last_success)

        cur.execute("""
            SELECT
                started_at,
                finished_at,
                status,
                records_fetched,
                records_inserted,
                records_updated,
                error_message
            FROM public.sync_runs
            ORDER BY started_at DESC
            LIMIT 1
        """)

        latest = cur.fetchone()

        print("\nLatest sync run:")

        if latest:
            print("Started:", latest[0])
            print("Finished:", latest[1])
            print("Status:", latest[2])
            print("Records fetched:", latest[3])
            print("Records inserted:", latest[4])
            print("Records updated:", latest[5])
            print("Message:", latest[6])

            if latest[2] == "partial":
                print("WARNING: Catch-up is incomplete.")
            elif latest[2] == "failed":
                print("WARNING: Latest sync failed.")
        else:
            print("No sync runs recorded.")

        cur.execute("""
            SELECT
                COUNT(*),
                MAX(start_time),
                ROUND(
                    EXTRACT(EPOCH FROM
                        (NOW() - MAX(start_time))
                    ) / 3600, 2
                )
            FROM public.matches
        """)

        matches, newest, age = cur.fetchone()

        print("\nDatabase freshness:")
        print("Total matches:", matches)
        print("Latest match:", newest)
        print("Data age in hours:", age)

        if age is None:
            print("WARNING: No match data available.")
        elif age > 24:
            print("WARNING: Latest match is over 24 hours old.")
        else:
            print("Latest match is within the last 24 hours.")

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

        print("\nLast 7 days - successful runs:")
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
