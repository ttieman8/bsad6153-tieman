# OpenDota Database Schema

## Entity-Relationship Diagram

```mermaid
erDiagram
    HEROES ||--o{ MATCH_HEROES : appears_in
    MATCHES ||--o{ MATCH_HEROES : contains

    HEROES {
        integer hero_id PK
        text hero_name UK
        timestamptz first_seen_at
        timestamptz last_updated_at
    }

    MATCHES {
        bigint match_id PK
        bigint match_seq_num UK
        timestamptz start_time
        integer duration
        integer lobby_type
        integer game_mode
        integer avg_rank_tier
        boolean radiant_win
        timestamptz first_seen_at
        timestamptz last_updated_at
    }

    MATCH_HEROES {
        bigint match_hero_id PK
        bigint match_id FK
        integer hero_id FK
        boolean win
        timestamptz first_seen_at
        timestamptz last_updated_at
    }

    PLAYERS {
        bigint account_id PK
        text personaname
        timestamptz first_seen_at
        timestamptz last_updated_at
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
