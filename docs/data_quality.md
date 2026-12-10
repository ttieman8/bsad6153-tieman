# Data Quality Report — Milestone 3

**Student:** Tyler Tieman  
**Project:** Dota 2 Analytics Assistant  
**Date:** December 9, 2026

## 1. Data Overview

The project collects public Dota 2 match statistics from the OpenDota API and stores them in a Supabase PostgreSQL database. GitHub Actions is used to automate data synchronization.

The following quality checks were conducted while the database was actively receiving new records. Therefore, total match counts vary between checks.

## 2. Missing and Invalid Values

At the time of testing, the database contained 94,806 matches.

| Quality Check | Result |
|---|---:|
| Missing average rank | 0 |
| Missing start time | 0 |
| Missing duration | 0 |
| Missing winner | 0 |
| Zero-duration matches | 137 |
| Negative-duration matches | 0 |

Approximately 0.14% of matches had a duration of zero. These records should be excluded from hero performance calculations.

## 3. Duplicate Records

The duplicate check returned:

- Total matches: 96,606
- Unique matches: 96,606
- Duplicate matches: 0

The match ID uniqueness check passed.

## 4. Hero Data Completeness

| Quality Check | Result |
|---|---:|
| Total matches | 98,306 |
| Matches with 10 hero records | 43,254 |
| Matches with fewer than 10 hero records | 55,052 |
| Matches with more than 10 hero records | 0 |
| Matches with no hero records | 135 |

Approximately 56% of matches contained fewer than 10 hero records. Possible explanations include incomplete source data, nonstandard game modes, and ingestion limitations.

Hero recommendations should use matches with valid durations and complete, validated hero records. Existing raw data will be preserved for auditing.

## 5. Historical Coverage and Freshness

Before resetting the synchronization watermark, the database contained 93,406 matches distributed across three dates.

| Date (UTC) | Matches |
|---|---:|
| November 2, 2026 | 606 |
| December 4, 2026 | 300 |
| December 7, 2026 | 92,500 |

Approximately 99.03% of these matches came from December 7.

The historical catch-up process was unable to finish within its configured page limit. On December 9, the synchronization watermark was reset to match ID 9127087609 to prioritize newer records.

This adjustment intentionally skipped part of the historical backlog without deleting existing match data. Historical coverage remains incomplete.

## 6. Fairness and Representation

The average match rank distribution was:

| Rank Group | Percentage |
|---|---:|
| Herald | 1.63% |
| Guardian | 6.04% |
| Crusader | 14.45% |
| Archon | 24.93% |
| Legend | 25.95% |
| Ancient | 16.34% |
| Divine | 10.67% |

Archon and Legend represented approximately 50.88% of the dataset, while Herald and Guardian represented only 7.67%.

Recommendations based on overall win rates may be less representative of lower-ranked players. The dataset does not establish whether these proportions reflect the overall Dota 2 player population.

The assistant should allow rank-specific analysis, disclose sample sizes, and communicate uncertainty when insufficient data is available.

## 7. Recommended Mitigations

- Exclude zero-duration matches from performance calculations.
- Validate hero records and team composition before calculating win rates.
- Maintain unique match IDs to prevent duplicate matches.
- Monitor data freshness and synchronization status.
- Use rank-specific statistics when possible.
- Disclose incomplete historical coverage.
- Monitor database storage usage.
- Avoid presenting hero recommendations as guaranteed outcomes.

## 8. Conclusion

The database passed the tested missing-value and duplicate-match checks. However, incomplete hero records, uneven rank representation, and historical coverage gaps remain important limitations.

The dataset can support hero selection analysis when appropriate validation and filtering are applied. These limitations should be communicated to users of the future analytics assistant.

Automated synchronization verification is still in progress and will be documented separately.
## 9. Additional Data Quality Verification

**Date:** December 10, 2026

| Quality Check | Result |
|---|---:|
| Players | 0 |
| Heroes | 128 |
| Matches | 153,406 |
| Match hero records | 1,032,820 |
| Sync runs | 20 |
| Orphaned match references | 0 |
| Orphaned hero references | 0 |
| Duplicate match-hero groups | 0 |
| Invalid rank values | 0 |

All four additional integrity checks passed.
Foreign key constraints protect against orphaned
match and hero references.

The players table is currently unused because
the project focuses on match and hero statistics.

The SQL queries supporting these checks will be
stored in db/quality_checks.sql.
