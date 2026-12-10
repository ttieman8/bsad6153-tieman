Data Dictionary
Source
API Name: OpenDota

Base URL: https://api.opendota.com/api

Documentation: https://docs.opendota.com/

Authentication: No API key required for low-volume usage.

Resource Type: Public Match
One record represents one Dota 2 match that has been recorded by OpenDota.

Important Fields
Field	Type	Example	Meaning
match_id	Integer	9072502272	Unique match identifier
match_seq_num	Integer	7618576717	Sequence number
radiant_win	Boolean	false	Whether Radiant team won
start_time	Integer	1793578615	Match start timestamp
duration	Integer	3600	Match duration in seconds
lobby_type	Integer	14	Type of lobby
game_mode	Integer	13	Game mode
avg_rank_tier	Integer	23	Average player rank
num_rank_tier	Integer	1	Number of ranked participants
Identifiers
Primary Key:

match_id
Relationships
Each match contains information about players, teams, ranks, and outcomes.

Update Behavior
New matches are constantly added throughout the day. Historical matches normally do not change after completion.

Resource Types
Match
One record represents one completed Dota 2 match.

Hero
One record represents a playable hero in Dota 2.

Relationships
Matches contain hero identifiers.

The hero_id field links match data to hero records.

A hero can appear in many matches.

Surprises
Some fields may be null.
Match durations vary greatly.
Rank information is not always available.
Ethics Check
The data is publicly available gameplay data.

No personally sensitive information is stored.

The worst realistic harm would be misuse of gameplay statistics or player rankings.

Only authorized users of the application should be allowed to modify stored records.
## Data Lineage and Transformations

### Data Source

Source: OpenDota Public API
Base URL: https://api.opendota.com/api

The ingestion pipeline retrieves public match
statistics and hero information from OpenDota.

### Data Flow

OpenDota API -> Python ingestion script ->
Supabase PostgreSQL -> Read-only application

GitHub Actions automates the ingestion process.

### Data Transformations

- Match timestamps are converted to UTC.
- Rank values outside the valid range of 1-80
  are converted to NULL.
- Hero identifiers are checked against valid
  hero records before insertion.
- Hero win outcomes are derived from team
  membership and the match winner.
- Duplicate records are prevented using
  unique keys and upsert operations.
- Existing records are updated only when
  their values change.

### Data Freshness

The GitHub Actions workflow is configured to
run every hour at minute 17.

Under normal conditions, the intended refresh
interval is approximately one hour plus
processing time and scheduling delays.

Actual freshness may be significantly worse
during API failures, scheduling delays, or
historical backlog processing.

A guaranteed worst-case freshness interval
cannot currently be established because the
historical backlog remains incomplete.

The application should disclose stale data
rather than present historical statistics
as current information.

### Ownership and Monitoring

Project owner: Tyler Tieman

Responsibilities:
- Monitor GitHub Actions execution history.
- Review sync_runs for failed or partial runs.
- Investigate API errors and ingestion failures.
- Verify data quality and reference SQL answers.
- Maintain database credentials securely.

GitHub Actions failure notifications and the
sync_runs table provide monitoring mechanisms.
Partial runs require additional inspection
because they may appear successful in GitHub.

### Change Log

December 2026:
- Established the PostgreSQL database schema.
- Implemented automated incremental ingestion.
- Added watermark and pagination checkpoints.
- Added duplicate prevention and retry logic.
- Increased the ingestion page limit to 300.
- Configured hourly scheduled synchronization.

December 10, 2026:
- Verified all 17 reference SQL queries.
- Compared baseline and updated answers.
- Verified zero duplicate match IDs and
  zero duplicate match-hero groups.
- Completed controlled connection failure
  and identical-input replay tests.

Historical coverage and the required 48-hour
successful synchronization period remain
outstanding verification items.
