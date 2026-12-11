# Milestone 4 – Application Code Tour

**Student:** Tyler Tieman  
**Project:** Dota 2 Analytics Assistant  
**Application file:** `app/streamlit_app.py`  
**Verification date:** December 9, 2026

## 1. Database Connection

**Lines 25–37**

The `run_query()` function connects to Supabase PostgreSQL using the `APP_DATABASE_URL` environment variable. The application is configured to use the restricted `app_reader` database role rather than the administrator account.

Line 32 executes SQL using psycopg with separate parameters. Lines 33–37 convert the results into a pandas DataFrame.

**Verdict:** Correct.

**Reason:** The local terminal permission test confirmed that the application connects as `app_reader` and that an attempted UPDATE operation was denied. A separate deployed-credential permission test remains pending.

## 2. SQL Queries and Parameterization

- Lines 57–63: Retrieves the latest successful synchronization.
- Lines 133–141: Counts heroes, matches, and hero appearances.
- Lines 203–220: Calculates hero win rates.
- Lines 262–273: Calculates hero popularity.
- Lines 311–332: Retrieves statistics for higher-ranked matches.

Interactive filter values are passed as SQL parameters using `%s` placeholders rather than concatenating user input into SQL strings.

**Verdict:** Correct.

**Reason:** The deployed dashboard displayed 127 heroes, 123,406 matches, and 824,007 hero appearances, matching direct Supabase query results. Interactive filters also responded to changes.

Individual filtered statistics have not all been independently compared against SQL results.

## 3. Secrets and Authentication

**Lines 10, 27–30, 88–114, and 365–373**

The application loads environment variables using `load_dotenv()`.

Database credentials are retrieved from `APP_DATABASE_URL`, and the assistant password is retrieved from `APP_PASSWORD`.

Lines 105–108 use `hmac.compare_digest()` to compare passwords. Streamlit session state controls assistant access and supports signing out.

The public dashboard does not require authentication.

**Verdict:** Correct in code; runtime verification incomplete.

**Reason:** The code retrieves credentials from environment variables rather than hardcoding them. A separate deployed sign-in and sign-out test remains necessary.

## 4. Error Handling

**Lines 40–52, 65–67, 222–223, 275–276, and 334–335**

The `safe_query()` function catches exceptions and displays friendly warnings instead of exposing database exceptions or credentials.

Empty query results also produce informational messages.

**Verdict:** Correct.

**Reason:** During initial deployment, an incorrectly formatted database connection variable caused a connection failure. The application displayed a friendly warning. Correcting the environment variable restored database access.

## 5. Caching and Data Freshness

**Lines 12–15, 25, and 56–84**

Query results are cached for 600 seconds, or ten minutes. This is shorter than the scheduled hourly synchronization interval.

The freshness banner queries the `sync_runs` table for the latest successful synchronization and calculates the elapsed time.

The default freshness threshold is 24 hours.

**Verdict:** Correct.

**Reason:** The deployed website displayed a stale-data warning when the latest successful synchronization exceeded the freshness threshold.

Synchronization reliability remains unresolved, but the warning mechanism functions as intended.

## 6. Interactive Dashboard

**Lines 162–358**

The dashboard contains three analytical views:

- Hero win rates
- Hero popularity
- Higher-ranked matches

Lines 165–183 define the interactive filters for minimum appearances, number of heroes displayed, and minimum match rank tier.

**Verdict:** Correct.

**Reason:** All three views displayed charts on the deployed website, and the filters responded to user input.

## 7. Limitations and Attribution

**Lines 376–407**

The About section identifies OpenDota as the data source, explains caching and hosting limitations, describes CSV downloads, and warns that the database sample may be incomplete or may not represent the current game patch.

**Verdict:** Correct.

**Reason:** The application communicates its limitations rather than presenting historical statistics as guaranteed gameplay recommendations.

## 8. Dashboard Improvement – CSV Downloads

- Lines 239–245: Win rate CSV download.
- Lines 288–294: Popularity CSV download.
- Lines 347–353: Higher-ranked statistics CSV download.

Following two timed usage tests, CSV download buttons were added to all three dashboard views.

The buttons convert filtered pandas DataFrames into CSV files without modifying the database.

**Verdict:** Correct.

**Reason:** All three CSV files downloaded successfully from the public website on December 9, 2026.

**Implementation commit:** `74ae287`

Download functionality was verified, although CSV contents have not been independently compared against SQL results.

## 9. AI Mistake and Correction

ChatGPT initially generated application code-tour line references without directly checking the final numbered source file.

Several references were inaccurate. For example:

| Code section | Previous AI reference | Verified reference |
|---|---|---|
| Database connection | 25–38 | 25–37 |
| Database summary SQL | 134–142 | 133–141 |
| Hero popularity SQL | 263–274 | 262–273 |
| Higher-ranked SQL | 312–333 | 311–332 |
| About section | 377–408 | 376–407 |

**Verdict on original AI output:** Incorrect line references; corrected.

To verify the actual source code, I updated my local milestone-4 branch and ran:

```bash
git switch milestone-4
git pull origin milestone-4
nl -ba app/streamlit_app.py
```

The numbered output confirmed that the application contains 407 lines. The code-tour references were corrected using this output.

This demonstrates why AI-generated documentation should be checked against the actual source code rather than accepted without verification.

## 10. AI Review and Student Verification

ChatGPT assisted with application development, code explanations, documentation, troubleshooting, and the CSV download improvement.

I tested the deployed dashboard, compared database totals against Supabase, tested interactive filters, downloaded all three CSV files, and confirmed that the local application database role cannot update the heroes table.

I also retrieved the latest numbered source code to support verification of the code tour.

The remaining synchronization freshness issue and incomplete verification tasks are documented rather than treated as resolved.

The chatbot and agent will be developed in Milestones 5 and 6.
