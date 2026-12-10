# Automated Sync Testing

## Project: Dota 2 Analytics Assistant
**Student:** Tyler Tieman  
**Milestone:** 3  
**Date:** December 9, 2026

## 1. Automated Sync

The OpenDota ingestion pipeline uses GitHub Actions to automatically retrieve match data and store it in the Supabase PostgreSQL database.

The workflow supports both scheduled and manual execution.

## 2. Workflow Test Results

| Run | Date | Trigger | Result | Duration |
|---|---|---|---|---|
| #20 | December 7 | Manual | Passed | 5m 34s |
| #21 | December 8 | Scheduled | Passed | 5m 40s |
| #22 | December 8 | Scheduled | Passed | 5m 38s |
| #23 | December 9 | Scheduled | Passed | 5m 42s |
| #24 | December 9 | Manual | Passed | 17m 5s |
| #25 | December 9 | Manual | Passed | 17m 4s |

These results demonstrate that both scheduled and manual workflow executions can complete successfully.

## 3. Duplicate Prevention

A SQL verification query was executed against the matches table.

Results:

- Total matches: 96,606
- Unique matches: 96,606
- Duplicate matches: 0

The database contained no duplicate match IDs at the time of testing.

## 4. Troubleshooting and Recovery

Earlier workflow executions experienced failures and timeouts.

The ingestion page limit was increased from 100 to 300 to improve the amount of data processed per execution.

On December 9, the sync watermark was manually advanced and the pagination cursor was cleared to restart synchronization from a newer checkpoint.

This intervention may have skipped historical records. Complete historical coverage has not been verified.

## 5. Read-Only Reference SQL Verification

The golden question verification workflow successfully connected using the app_reader database role.

- Total golden questions: 22
- Reference SQL queries passed: 17
- Failed SQL queries: 0
- Behavior-only questions skipped: 5
- All 17 reference queries returned non-empty results.

Additional permission tests confirmed that app_reader can read the matches and sync_runs tables but cannot execute INSERT or DELETE operations against the matches table.

Baseline reference answers were saved in evals/baseline_results.json for comparison after two scheduled syncs.

The five behavior-only questions will require separate behavioral testing.

## 6. 48-Hour Automatic Sync Verification

Status: In progress.

Successful scheduled runs have been observed on December 8 and December 9.

Following the December 9 recovery intervention, the automated pipeline will continue to be monitored for 48 hours.

Final workflow results and database growth will be documented after the monitoring period.

## 7. Evidence

- [OpenDota Automatic Sync](https://github.com/ttieman8/bsad6153-tieman/actions/workflows/sync.yml)
- [Golden Question Verification](https://github.com/ttieman8/bsad6153-tieman/actions/workflows/check_reference.yml)
- [Data Quality Report](data_quality.md)

## 8. Conclusion

Scheduled and manual sync executions have completed successfully, duplicate prevention has been verified, and all 17 reference SQL queries executed successfully using the read-only database role.
## 9. Database Status Verification

On December 9, 2026, the updated verification workflow completed successfully in 16 seconds.

Database status results:

- Total matches: 123,406
- Data freshness: 1.72 hours
- Latest sync status: Partial
- Records fetched during latest sync: 30,127
- Records inserted during latest sync: 228,799
- Records updated: 0
- Successful sync runs in the last seven days: 1
- Failed or partial runs in the last seven days: 18

The database contains recent match data. However, historical catch-up remains incomplete, and pagination progress has been saved for subsequent runs.

The verification workflow passed, but this does not establish that the historical catch-up or 48-hour automatic sync requirement is complete.

Evidence:
https://github.com/ttieman8/bsad6153-tieman/actions/runs/48440468861

The final 48-hour monitoring period and historical data coverage remain outstanding verification items.
## 9. Updated Golden-Question Verification

Date: December 10, 2026

The updated golden-question set was tested using
the read-only app_reader database role.

- Total questions: 22
- Baseline questions: 8
- Reference SQL queries passed: 17
- Failed queries: 0
- Behavior-only questions skipped: 5
- Reference answers changed: 15
- Reference answers unchanged: 2

Baseline: December 9, 2026, 23:40 UTC
Follow-up: December 10, 2026, 21:12 UTC

| Measurement | Baseline | Follow-up |
|---|---:|---:|
| Total matches | 123406 | 166306 |
| Heroes | 127 | 128 |
| Hero appearances | 824007 | 1122998 |
| Largo win rate | 62.38% | 63.44% |
| Pudge win rate | 49.50% | 49.24% |
| Duplicate matches | 0 | 0 |

The database gained 42,900 matches between
evaluations. All 17 reference queries returned
non-empty results.

Q12 and Q15 remained unchanged. The latest match
timestamp remained unchanged because the sync
was processing an older historical backlog.
The duplicate match count remained zero.

These results demonstrate that reference answers
respond to changes in the underlying database.

The requirement for two intervening scheduled
syncs has not yet been fully verified.

The synchronization backlog remains incomplete.
GitHub Actions reports successful execution,
but the database records partial synchronization
runs. The professor was contacted on December 10
regarding the outstanding 48-hour requirement.
## 10. Controlled Failure and Recovery Tests

Date: December 10, 2026

### Test 1: Invalid Ingestion Database Connection

Action: Ran ingest/sync.py using an intentionally
unreachable database connection.

Expected: The script detects the connection failure
and exits with a nonzero status.

Actual output:
- Sync failed: OperationalError
- Unable to record failure in database
- Exit code: 1

Result: PASS

The production database was not modified by this
test. A sync_runs entry could not be created because
the test database was intentionally unreachable.

### Test 2: Invalid Reference Verification Connection

Action: Ran evals/check_reference.py using an
intentionally unreachable APP_DATABASE_URL.

Expected: The verification script fails without
modifying production data.

Actual: Connection refused, OperationalError,
and exit code 1.

Result: PASS

This tests the evaluation pipeline rather than
the ingestion pipeline.

### Recovery Evidence

Historical sync_runs records show:

| Run ID | Status | Records inserted |
|---|---|---:|
| 11 | failed | 0 |
| 12 | failed | 76120 |
| 13 | failed | 76629 |
| 14 | partial | 77483 |
| 20 | partial | 238814 |

The pipeline resumed processing following earlier
failures. Historical catch-up remains incomplete.

### Duplicate Prevention During Recovery

SQL verification on December 10 returned:

- Total matches: 177906
- Unique matches: 177906
- Duplicate match IDs: 0
- Duplicate match-hero groups: 0

Result: PASS

These checks demonstrate duplicate prevention
during ongoing synchronization. An identical-input
replay test has not yet been performed.

Two controlled failure tests were completed,
including one ingestion-specific test. A second
controlled ingestion-specific test remains outstanding.
## 11. Controlled Idempotency Test

Date: December 10, 2026

Action: Executed the actual bulk_upsert function
twice using two identical sample records in an
isolated PostgreSQL temporary table.

Expected: The first execution inserts two records.
The second execution inserts zero records and
updates zero records.

Actual results:

| Measurement | First run | Second run |
|---|---:|---:|
| Records inserted | 2 | 0 |
| Records updated | 0 | 0 |
| Final row count | 2 | 2 |

Result: PASS

The upsert function successfully prevented
duplicate inserts and unnecessary updates when
identical input was processed twice.

The transaction was rolled back. No production
database changes were committed.

This was an isolated ingestion component test,
not a full end-to-end synchronization run.
No sync_runs entry was generated.

Two ingestion-specific controlled tests have now
been completed: database connection failure
and identical-input replay.
