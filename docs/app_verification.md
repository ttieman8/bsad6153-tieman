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

The application uses `APP_DATABASE_URL` with the restricted `app_reader` database role.

I verified the following permissions on the heroes table in Supabase:

| Permission | Allowed |
|---|---|
| SELECT | Yes |
| INSERT | No |
| UPDATE | No |
| DELETE | No |

I also connected using the local application's database credentials and attempted an UPDATE operation.

The local write-denial test passed.

### Deployed Database Credential Verification

On December 9, 2026, I tested the database credentials configured in Render using a local Python terminal connection.

The following SQL statement was used to test write permissions without targeting any existing records:

```sql
UPDATE public.heroes
SET hero_name = hero_name
WHERE FALSE;
```

The terminal returned:

```text
Connected as: app_reader
PASS: UPDATE permission denied
```

- Database role: app_reader
- Attempted UPDATE operation: Denied
- Transaction rolled back: Yes
- Database records modified: None
- Verification status: PASS

This confirms that the tested deployment credentials cannot modify records in the heroes table through an UPDATE operation.

The test was conducted locally using the Render connection credentials rather than directly inside the Render server.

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

The last recorded successful synchronization was December 4, 2026, at 06
## 11. Final Security and Authentication Verification

**Test date:** December 9, 2026

### Repository Security

| Security Check | Result |
|---|---|
| Only `.env.example` tracked | PASS |
| Root `.env` absent from accessible Git history | PASS |
| Database credential pattern search | PASS |
| Local `.env` ignored by Git | PASS |
| APP_DATABASE_URL configured in Render | PASS |
| APP_PASSWORD configured in Render | PASS |
| Administrator DATABASE_URL absent from Render settings | PASS |
| Deployed credential UPDATE permission denied | PASS |

No matching database credential strings were identified by the Git history search. These checks are limited to the tested patterns and do not constitute an exhaustive security audit.

### Authentication Testing

| Authentication Test | Observed Result | Status |
|---|---|---|
| Incorrect password | Access denied | PASS |
| Correct password | Assistant section unlocked | PASS |
| Sign out | Password form restored | PASS |

All three authentication tests were completed successfully on the deployed website.

The public analytical dashboard remains accessible without authentication, while the assistant section requires a password.
