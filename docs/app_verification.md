# Milestone 4 – Application Verification

**Student:** Tyler Tieman  
**Project:** Dota 2 Analytics Assistant  
**Test date:** December 9, 2026  
**Branch:** milestone-4  
**Public application:** https://dota2-analytics-tieman.onrender.com/

## 1. Database Accuracy

I compared the database overview displayed in the application against a direct SQL query executed in Supabase.

| Metric | Supabase Result | Application Result | Status |
|---|---:|---:|---|
| Total heroes | 127 | 127 | PASS |
| Total matches | 123,406 | 123,406 | PASS |
| Hero appearances | 824,007 | 824,007 | PASS |

All three values matched exactly at the time of testing.

### Verification SQL

```sql
SELECT
    (SELECT COUNT(*) FROM public.heroes)
        AS total_heroes,
    (SELECT COUNT(*) FROM public.matches)
        AS total_matches,
    (SELECT COUNT(*) FROM public.match_heroes)
        AS hero_appearances;
```

## 2. Read-Only Database Permissions

The application uses APP_DATABASE_URL with the restricted app_reader database role.

I verified the following permissions on the heroes table in Supabase:

| Permission | Allowed |
|---|---|
| SELECT | Yes |
| INSERT | No |
| UPDATE | No |
| DELETE | No |

I also connected using the local application's database credentials and attempted an UPDATE operation.

The terminal returned:

```text
Connected as: app_reader
PASS: Write operation denied.
Transaction rolled back. No data changed.
```

The local write-denial test passed. The deployed application is configured to use the app_reader connection, although a separate write-denial test from the deployed environment has not been performed.

## 3. Dashboard and Interactive Filters

| Feature | Observed Result | Status |
|---|---|---|
| Hero Win Rates | Chart loaded successfully | PASS |
| Hero Popularity | Chart loaded successfully | PASS |
| Higher-Ranked Matches | Chart loaded successfully | PASS |
| Minimum appearances | Control changed from 10 to 100 | PASS |
| Number of heroes | Changed from 10 to 5; five bars displayed | PASS |
| Minimum rank tier | Changed from 50 to 60; chart loaded | PASS |

These tests verified the visible dashboard behavior. Individual filtered values were not independently compared against SQL.

## 4. Data Freshness

The application correctly displayed a stale-data warning.

The last recorded successful synchronization was December 4, 2026, at 06:19 UTC. During public application testing, the reported synchronization age was approximately 139.5 hours.

The warning prevents users from assuming that the displayed statistics are current. The automatic synchronization issue remains unresolved and is being addressed separately.

## 5. Error Handling

During initial testing, the application encountered a database connection problem. Instead of displaying database credentials or raw database exceptions, it displayed a friendly message indicating that data was temporarily unavailable.

The Render environment variable contained an incorrectly formatted connection string. After correcting the value and redeploying, the database overview and charts loaded successfully.

## 6. Public Deployment

The application was successfully deployed using Render's free web service.

- HTTPS access: PASS
- Database connectivity: PASS
- Dashboard visualization loading: PASS
- Interactive controls: PASS
- Freshness
