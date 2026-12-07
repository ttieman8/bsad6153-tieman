import os
import time
from datetime import datetime, timezone

import psycopg
import requests
from dotenv import load_dotenv

load_dotenv()

BASE_URL = 'https://api.opendota.com/api'
MAX_RETRIES = 5
MAX_PAGES = 100

TRIGGER = (
    'schedule'
    if os.getenv('GITHUB_EVENT_NAME') == 'schedule'
    else 'manual'
)

started_at = datetime.now(timezone.utc)
fetched = inserted = updated = 0


def fetch(endpoint, params=None):
    for attempt in range(MAX_RETRIES):
        try:
            response = requests.get(
                f'{BASE_URL}/{endpoint}',
                params=params,
                timeout=30,
            )

            if response.status_code == 429 or response.status_code >= 500:
                if attempt == MAX_RETRIES - 1:
                    raise RuntimeError(
                        f'API retry limit reached: HTTP {response.status_code}'
                    )
                time.sleep(min(60 * 2 ** attempt, 300))
                continue

            response.raise_for_status()
            return response.json()

        except requests.exceptions.RequestException:
            if attempt == MAX_RETRIES - 1:
                raise
            time.sleep(2 ** attempt)

    raise RuntimeError('API retry limit reached')


def upsert(cur, table, keys, values):
    global inserted, updated

    columns = list(values)
    changes = [c for c in columns if c not in keys]

    where = ' AND '.join(f'{k} = %s' for k in keys)

    cur.execute(
        f'SELECT 1 FROM public.{table} WHERE {where}',
        tuple(values[k] for k in keys),
    )

    exists = cur.fetchone() is not None

    assignments = ', '.join(
        f'{c} = EXCLUDED.{c}' for c in changes
    )

    differences = ' OR '.join(
        f'{table}.{c} IS DISTINCT FROM EXCLUDED.{c}'
        for c in changes
    )

    placeholders = ', '.join(['%s'] * len(columns))

    cur.execute(
        f'''
        INSERT INTO public.{table} ({', '.join(columns)})
        VALUES ({placeholders})
        ON CONFLICT ({', '.join(keys)}) DO UPDATE SET
        {assignments}, last_updated_at = NOW()
        WHERE {differences}
        ''',
        tuple(values[c] for c in columns),
    )

    if cur.rowcount:
        if exists:
            updated += 1
        else:
            inserted += 1


def log_run(cur, status, error=None):
    cur.execute(
        '''
        INSERT INTO public.sync_runs
        (started_at, finished_at, status, records_fetched,
         records_inserted, records_updated, error_message, trigger)
        VALUES (%s, NOW(), %s, %s, %s, %s, %s, %s)
        ''',
        (
            started_at, status, fetched,
            inserted, updated, error, TRIGGER
        ),
    )


def save_match(cur, m, valid_heroes):
    rank = m.get('avg_rank_tier')

    if rank is not None and not 1 <= rank <= 80:
        rank = None

    upsert(cur, 'matches', ['match_id'], {
        'match_id': m['match_id'],
        'match_seq_num': m.get('match_seq_num'),
        'start_time': datetime.fromtimestamp(
            m['start_time'], timezone.utc
        ),
        'duration': m['duration'],
        'lobby_type': m.get('lobby_type'),
        'game_mode': m.get('game_mode'),
        'avg_rank_tier': rank,
        'radiant_win': m['radiant_win'],
    })

    for team, win in [
        ('radiant_team', m['radiant_win']),
        ('dire_team', not m['radiant_win']),
    ]:
        for hero_id in m.get(team, []):
            if hero_id in valid_heroes:
                upsert(
                    cur,
                    'match_heroes',
                    ['match_id', 'hero_id'],
                    {
                        'match_id': m['match_id'],
                        'hero_id': hero_id,
                        'win': win,
                    },
                )


def main():
    global fetched, inserted, updated

    committed_inserted = 0
    committed_updated = 0
    complete = False

    try:
        with psycopg.connect(
            os.environ['DATABASE_URL'],
            connect_timeout=15,
        ) as conn:

            with conn.cursor() as cur:

                cur.execute(
                    '''
                    SELECT watermark, next_cursor, target_watermark
                    FROM public.sync_state
                    WHERE source = 'opendota'
                    '''
                )

                state = cur.fetchone()

                if state is None:
                    raise RuntimeError('Missing OpenDota sync state')

                watermark, cursor, target = state

                print(
                    f'Watermark: {watermark}, '
                    f'Cursor: {cursor}, Target: {target}',
                    flush=True,
                )

                heroes = fetch('heroes')
                valid_heroes = {h['id'] for h in heroes}
                fetched = len(heroes)

                for h in heroes:
                    upsert(cur, 'heroes', ['hero_id'], {
                        'hero_id': h['id'],
                        'hero_name': h['localized_name'],
                    })

                conn.commit()
                committed_inserted = inserted
                committed_updated = updated

                for page in range(MAX_PAGES):

                    params = (
                        {} if cursor is None
                        else {'less_than_match_id': cursor}
                    )

                    batch = fetch('publicMatches', params)

                    if not batch:
                        raise RuntimeError(
                            'API returned no matches before watermark'
                        )

                    if target is None:
                        target = max(m['match_id'] for m in batch)

                    next_cursor = min(
                        m['match_id'] for m in batch
                    )

                    if cursor is not None and next_cursor >= cursor:
                        raise RuntimeError(
                            'Pagination stopped advancing'
                        )

                    matches = {
                        m['match_id']: m
                        for m in batch
                        if watermark <= m['match_id'] <= target
                    }

                    fetched += len(matches)

                    for m in matches.values():
                        save_match(cur, m, valid_heroes)

                    if next_cursor <= watermark:

                        cur.execute(
                            '''
                            UPDATE public.sync_state
                            SET watermark = %s,
                                next_cursor = NULL,
                                target_watermark = NULL,
                                last_updated_at = NOW()
                            WHERE source = 'opendota'
                            ''',
                            (target,),
                        )

                        complete = True

                    else:

                        cur.execute(
                            '''
                            UPDATE public.sync_state
                            SET next_cursor = %s,
                                target_watermark = %s,
                                last_updated_at = NOW()
                            WHERE source = 'opendota'
                            ''',
                            (next_cursor, target),
                        )

                    conn.commit()

                    committed_inserted = inserted
                    committed_updated = updated

                    print(
                        f'Page {page + 1}: '
                        f'Saved {len(matches)} matches; '
                        f'oldest match {next_cursor}',
                        flush=True,
                    )

                    if complete:
                        break

                    cursor = next_cursor
                    time.sleep(3)

                if complete:
                    log_run(cur, 'success')
                else:
                    log_run(
                        cur,
                        'failed',
                        'Catch-up incomplete; progress saved for next run',
                    )

                conn.commit()

        print(f'Fetched: {fetched}')
        print(f'Inserted: {inserted}')
        print(f'Updated: {updated}')

        if complete:
            print('Sync successful')
        else:
            print(
                'Catch-up incomplete. Progress saved. '
                'Next run will resume automatically.'
            )
            raise SystemExit(1)

    except Exception as exc:

        inserted = committed_inserted
        updated = committed_updated

        error = (
            str(exc)
            if isinstance(exc, RuntimeError)
            else type(exc).__name__
        )

        print(f'Sync failed: {error}', flush=True)

        try:
            with psycopg.connect(
                os.environ['DATABASE_URL'],
                connect_timeout=15,
            ) as conn:
                with conn.cursor() as cur:
                    log_run(cur, 'failed', error)

        except Exception:
            print('Unable to record failure in database')

        raise SystemExit(1)


if __name__ == '__main__':
    main()
