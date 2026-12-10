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
