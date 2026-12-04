import json
import os
import psycopg
from dotenv import load_dotenv
from datetime import datetime, timezone

load_dotenv()

with open("data/raw/heroes.json") as f:
    heroes = json.load(f)

with open("data/raw/matches.json") as f:
    matches = json.load(f)

valid_heroes = {h["id"] for h in heroes}

hero_rows = [
    (h["id"], h["localized_name"])
    for h in heroes
]

match_rows = []
match_hero_rows = []

for m in matches:
    rank = m.get("avg_rank_tier")
    if rank is not None and not 1 <= rank <= 80:
        rank = None

    match_rows.append((
        m["match_id"],
        m.get("match_seq_num"),
        datetime.fromtimestamp(m["start_time"], timezone.utc),
        m["duration"],
        m.get("lobby_type"),
        m.get("game_mode"),
        rank,
        m["radiant_win"]
    ))

    for team, win in [
        ("radiant_team", m["radiant_win"]),
        ("dire_team", not m["radiant_win"])
    ]:
        for hero_id in m.get(team, []):
            if hero_id in valid_heroes:
                match_hero_rows.append(
                    (m["match_id"], hero_id, win)
                )

print("Connecting to Supabase...", flush=True)

with psycopg.connect(
    os.environ["DATABASE_URL"], connect_timeout=15
) as conn:
    with conn.cursor() as cur:

        print("Loading heroes...", flush=True)
        cur.executemany("""
            INSERT INTO public.heroes
            (hero_id, hero_name)
            VALUES (%s, %s)
            ON CONFLICT (hero_id) DO UPDATE
            SET hero_name = EXCLUDED.hero_name,
                last_updated_at = NOW()
        """, hero_rows)

        print("Loading matches...", flush=True)
        cur.executemany("""
            INSERT INTO public.matches (
                match_id, match_seq_num, start_time,
                duration, lobby_type, game_mode,
                avg_rank_tier, radiant_win
            )
            VALUES (%s,%s,%s,%s,%s,%s,%s,%s)
            ON CONFLICT (match_id) DO NOTHING
        """, match_rows)

        print("Loading match heroes...", flush=True)
        cur.executemany("""
            INSERT INTO public.match_heroes
            (match_id, hero_id, win)
            VALUES (%s,%s,%s)
            ON CONFLICT (match_id, hero_id)
            DO NOTHING
        """, match_hero_rows)

    conn.commit()

    with conn.cursor() as cur:
        for table in ["heroes", "matches", "match_heroes"]:
            cur.execute(f"SELECT COUNT(*) FROM public.{table}")
            print(f"{table}: {cur.fetchone()[0]}")

print("Data loaded successfully!")
