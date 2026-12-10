import os

import psycopg
from psycopg.rows import dict_row
from dotenv import load_dotenv

load_dotenv()

MAX_ROWS = 20
FRESHNESS_HOURS = float(
    os.getenv("FRESHNESS_HOURS", "24")
)


def query(sql, params=()):
    with psycopg.connect(
        os.environ["APP_DATABASE_URL"],
        connect_timeout=10,
        row_factory=dict_row,
        options="-c statement_timeout=20000"
    ) as conn:
        conn.execute("SET TRANSACTION READ ONLY")
        return conn.execute(sql, params).fetchmany(MAX_ROWS)


def validate_int(value, minimum, maximum):
    if type(value) is not int or not minimum <= value <= maximum:
        raise ValueError(
            f"Expected an integer from {minimum} to {maximum}."
        )


def get_data_freshness():
    return query("""
        SELECT
            run_id,
            finished_at AS last_sync,
            ROUND(
                EXTRACT(EPOCH FROM (NOW() - finished_at))
                / 3600, 2
            ) AS hours_old,
            finished_at < NOW() -
                (%s * INTERVAL '1 hour') AS stale
        FROM public.sync_runs
        WHERE status = %s
          AND finished_at IS NOT NULL
        ORDER BY finished_at DESC, run_id DESC
        LIMIT 1
    """, (FRESHNESS_HOURS, "success"))


def get_database_summary(days=7):
    validate_int(days, 1, 365)

    return query("""
        SELECT
            (SELECT COUNT(*) FROM public.matches)
                AS total_matches,
            (SELECT COUNT(*) FROM public.heroes)
                AS total_heroes,
            (SELECT COUNT(*) FROM public.match_heroes)
                AS hero_appearances,
            (SELECT ROUND(AVG(duration) / 60.0, 2)
                FROM public.matches WHERE duration > 0)
                AS average_duration_minutes,
            (SELECT COUNT(*) FROM public.matches
                WHERE start_time >= NOW() -
                    (%s * INTERVAL '1 day'))
                AS recent_matches,
            (SELECT MAX(start_time) FROM public.matches)
                AS latest_match,
            (SELECT MIN(start_time) FROM public.matches)
                AS earliest_match,
            (SELECT COUNT(*) - COUNT(DISTINCT match_id)
                FROM public.matches)
                AS duplicate_matches,
            (SELECT COUNT(*) FROM public.matches
                WHERE duration = 0)
                AS zero_duration_matches,
            (SELECT COUNT(*) FROM (
                SELECT match_id
                FROM public.match_heroes
                GROUP BY match_id
                HAVING COUNT(*) = 10
            ) complete)
                AS complete_matches,
            (SELECT MIN(match_id) FROM public.matches)
                AS first_match_id,
            (SELECT MAX(match_id) FROM public.matches)
                AS last_match_id
    """, (days,))


def get_hero_rankings(
    mode="popularity",
    limit=10,
    min_appearances=10,
    days=90,
    min_rank=50
):
    validate_int(limit, 1, MAX_ROWS)
    validate_int(min_appearances, 1, 10000)
    validate_int(days, 1, 365)
    validate_int(min_rank, 1, 80)

    if mode == "popularity":
        return query("""
            SELECT h.hero_id, h.hero_name,
                COUNT(*) AS appearances,
                ROUND(
                    100.0 * AVG(mh.win::int), 2
                ) AS win_rate
            FROM public.heroes h
            JOIN public.match_heroes mh
                ON h.hero_id = mh.hero_id
            GROUP BY h.hero_id, h.hero_name
            ORDER BY appearances DESC, h.hero_name
            LIMIT %s
        """, (limit,))

    if mode == "win_rate":
        return query("""
            SELECT h.hero_id, h.hero_name,
                COUNT(*) AS appearances,
                ROUND(
                    100.0 * AVG(mh.win::int), 2
                ) AS win_rate
            FROM public.heroes h
            JOIN public.match_heroes mh
                ON h.hero_id = mh.hero_id
            GROUP BY h.hero_id, h.hero_name
            HAVING COUNT(*) >= %s
            ORDER BY win_rate DESC NULLS LAST,
                h.hero_name
            LIMIT %s
        """, (min_appearances, limit))

    if mode == "recent":
        return query("""
            SELECT h.hero_id, h.hero_name,
                COUNT(*) AS recent_matches
            FROM public.heroes h
            JOIN public.match_heroes mh
                ON h.hero_id = mh.hero_id
            JOIN public.matches m
                ON mh.match_id = m.match_id
            WHERE m.start_time >= NOW() -
                (%s * INTERVAL '1 day')
            GROUP BY h.hero_id, h.hero_name
            ORDER BY recent_matches DESC, h.hero_name
            LIMIT %s
        """, (days, limit))

    if mode == "higher_rank":
        return query("""
            SELECT h.hero_id, h.hero_name,
                COUNT(*) AS appearances,
                ROUND(
                    AVG(m.avg_rank_tier), 2
                ) AS average_rank
            FROM public.heroes h
            JOIN public.match_heroes mh
                ON h.hero_id = mh.hero_id
            JOIN public.matches m
                ON mh.match_id = m.match_id
            WHERE m.avg_rank_tier >= %s
            GROUP BY h.hero_id, h.hero_name
            ORDER BY appearances DESC, h.hero_name
            LIMIT %s
        """, (min_rank, limit))

    raise ValueError("Unsupported ranking mode.")


def get_hero_stats(hero_name):
    if not isinstance(hero_name, str):
        raise ValueError("Hero name must be text.")

    hero_name = hero_name.strip()

    if not 1 <= len(hero_name) <= 80:
        raise ValueError("Invalid hero name length.")

    return query("""
        SELECT h.hero_id, h.hero_name,
            COUNT(*) AS appearances,
            COUNT(mh.win) AS known_outcomes,
            COUNT(*) FILTER (WHERE mh.win)
                AS wins,
            ROUND(
                100.0 * AVG(mh.win::int), 2
            ) AS win_rate
        FROM public.heroes h
        JOIN public.match_heroes mh
            ON h.hero_id = mh.hero_id
        WHERE LOWER(h.hero_name) = LOWER(%s)
        GROUP BY h.hero_id, h.hero_name
        LIMIT 1
    """, (hero_name,))


def get_rank_distribution():
    return query("""
        SELECT
            avg_rank_tier / 10 AS rank_group,
            COUNT(*) AS matches,
            MIN(match_id) AS first_match_id,
            MAX(match_id) AS last_match_id
        FROM public.matches
        WHERE avg_rank_tier IS NOT NULL
        GROUP BY 1
        ORDER BY 1
        LIMIT %s
    """, (MAX_ROWS,))


TOOL_FUNCTIONS = {
    "get_data_freshness": get_data_freshness,
    "get_database_summary": get_database_summary,
    "get_hero_rankings": get_hero_rankings,
    "get_hero_stats": get_hero_stats,
    "get_rank_distribution": get_rank_distribution,
}
