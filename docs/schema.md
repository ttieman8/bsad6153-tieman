# OpenDota Database Schema

## Entity-Relationship Diagram

```mermaid
erDiagram
    HEROES ||--o{ MATCH_HEROES : appears_in
    MATCHES ||--o{ MATCH_HEROES : contains

    HEROES {
        int hero_id PK
        string hero_name UK
    }

    MATCHES {
        bigint match_id PK
        bigint match_seq_num UK
        timestamp start_time
        int duration
        int avg_rank_tier
        boolean radiant_win
    }

    MATCH_HEROES {
        bigint match_hero_id PK
        bigint match_id FK
        int hero_id FK
        boolean win
    }

    PLAYERS {
        bigint account_id PK
        string personaname
    }
```

## Table Descriptions

- **Heroes:** One row represents a playable Dota 2 hero.
- **Matches:** One row represents a completed Dota 2 match collected from OpenDota.
- **Match_Heroes:** One row represents a hero appearing in a specific match and records whether that hero won or lost.
- **Players:** Reserved for future player-level analysis. This table is currently empty and has no relationships with the other tables.

## Design Decision

I chose to use a separate Match_Heroes junction table instead of storing hero information directly in Matches. A hero can appear in many matches, and a match can contain many heroes. This design reduces duplication and makes it easier to calculate hero popularity and win rates.

The combination of match_id and hero_id is unique to prevent duplicate hero appearances within the same match.

The public match data does not provide the individual player information needed to populate the Players table, so I left it unused rather than creating incomplete player records.

## Data Validation

The database contains 606 unique matches, 127 heroes, and 5,910 match-hero records. Running the load script twice produced identical record counts.

The match-hero count is lower than ten heroes per match across all 606 matches. This is a data completeness limitation that should be investigated before drawing broader conclusions.

## Database Access Roles

The postgres owner role is used for data ingestion
and database administration.

The app_reader role is used for read-only application
access to players, heroes, matches, and match_heroes.

Verification:
- Owner database connection: passed.
- Application database connection: passed.
- SELECT permission: true for all four tables.
- INSERT, UPDATE, and DELETE permissions: false
  for all four tables.

Database credentials are stored locally in .env
and are not committed to GitHub.

## Clean-Start Verification

- Created a separate local PostgreSQL 17 database.
- Successfully executed db/schema.sql to create all four tables.
- Loaded 127 heroes, 606 matches, and 5,910 match-hero records into empty tables.
- Executed all five queries in db/queries.sql without errors.
- Independently tested fresh API collection, starting with zero matches and successfully collecting 600 unique matches and 127 heroes.
- All testing was performed without modifying the existing Supabase database.
- Fresh API collection and database loading were tested separately.
## Milestone 3: Read-Only Permission Verification

Date: December 9, 2026

The app_reader role was tested through GitHub Actions
using scripts/check_permissions.py.

| Test | Result |
|---|---|
| Connect as app_reader | PASS |
| SELECT matches | PASS - 123,406 records |
| SELECT sync_runs | PASS - 19 records |
| DELETE from matches | PASS - Permission denied |
| INSERT into matches | PASS - Permission denied |
| Reference SQL verification | 17 passed, 0 failed |

Row Level Security remains enabled. SELECT policies
allow app_reader to read authorized tables without
granting write permissions.

The INSERT and DELETE tests used zero-row operations
and transaction rollbacks to protect existing data.

The permission tests did not independently test UPDATE
or write access to every table.

Evidence:
https://github.com/ttieman8/bsad6153-tieman/actions/runs/48438576808/job/148783869419
