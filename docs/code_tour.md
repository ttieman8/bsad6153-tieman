# Milestone 4 – Application Code Tour

**Student:** Tyler Tieman  
**Project:** Dota 2 Analytics Assistant  
**Application file:** `app/streamlit_app.py`

## 1. Database Connection

**Lines 25–38**

The `run_query()` function connects to Supabase PostgreSQL using the `APP_DATABASE_URL` environment variable. The application uses the restricted `app_reader` database role rather than the administrator account. Queries are executed using psycopg, and results are converted into pandas DataFrames.

**Verification:** Correct. The terminal permission test confirmed that the application connects as `app_reader` and that an attempted UPDATE operation was denied.

## 2. SQL Queries and Parameterization

- Lines 58–64: Retrieves the latest successful synchronization.
- Lines 134–142: Counts heroes, matches, and hero appearances.
- Lines 204–221: Calculates hero win rates.
- Lines 263–274: Calculates hero popularity.
- Lines 312–333: Retrieves statistics for higher-ranked matches.

Interactive filter values are passed as SQL parameters using `%s` placeholders instead of being concatenated into SQL strings.

**Verification:** Correct. The deployed dashboard displayed 127 heroes, 123,406 matches, and 824,007 hero appearances, matching the direct Supabase query results. The dashboard also responded to changes in the interactive filters. Individual filtered statistics have not been independently compared against SQL results.

## 3. Secrets and Authentication

**Lines 11, 28–31, 89–115, and 366–374**

Database credentials and the assistant password are loaded from environment variables. The application uses `hmac.compare_digest()` to compare passwords. Streamlit session state controls assistant access and supports signing out.

The public dashboard does not require authentication, but the assistant section is password protected.

**Verification:** The code correctly retrieves credentials from environment variables. Authentication is implemented, although a separate deployed sign-in and sign-out test is needed to confirm its behavior.

## 4. Error Handling

**Lines 41–53, 66–68, 223–224, 276–277, and 335–336**

The `safe_query()` function catches exceptions and displays a friendly message rather than exposing database errors or credentials. Empty query results also produce informational messages.

**Verification:** Correct. During initial deployment, an incorrectly formatted database connection variable caused a connection failure. The application displayed a friendly warning rather than exposing the underlying database exception. Correcting the environment variable restored database access.

## 5. Caching and Data Freshness

**Lines 13–16, 26, and 57–85**

Query results are cached for 600 seconds, or 10 minutes. This is shorter than the scheduled hourly synchronization interval.

The freshness banner queries the `sync_runs` table and calculates the time since the latest successful synchronization. The default freshness threshold is 24 hours.

**Verification:** Correct. The deployed website displayed a stale-data warning when the last recorded successful synchronization exceeded the freshness threshold. The synchronization reliability issue remains unresolved, but the warning mechanism functions as intended.

## 6. Interactive Dashboard

**Lines 163–359**

The dashboard contains three analytical views:

- Hero win rates
- Hero popularity
- Higher-ranked matches

Users can adjust the minimum appearances, number of heroes displayed, and minimum match rank tier.

**Verification:** Correct. All three views displayed charts on the deployed website, and the filters responded to user input.

## 7. Limitations and Attribution

**Lines 377–408**

The About section identifies OpenDota as the data source, explains caching and hosting limitations, describes CSV download functionality, and warns that the available database sample may not represent all matches or the current game patch.

**Verification:** Correct. The code explicitly communicates these limitations rather than presenting the statistics as guaranteed gameplay recommendations.

## 8. AI Review and Student Verification

ChatGPT assisted with reviewing the application code, identifying relevant line numbers, and implementing the CSV download improvement.

I verified the deployed dashboard, compared database totals against Supabase, tested interactive filters, and confirmed that the application database role cannot update the heroes table.

The initial deployment connection error was corrected by removing the duplicated environment variable name from the connection value. The remaining synchronization freshness issue is documented rather than treated as resolved.

The chatbot and agent are not yet implemented and will be developed in Milestones 5 and 6.

## 9. Dashboard Improvement – CSV Downloads

- Lines 240–246: Win rate CSV download.
- Lines 289–295: Popularity CSV download.
- Lines 348–354: Higher-ranked statistics CSV download.

Following two timed usage tests, CSV download buttons were added to all three dashboard views. These buttons convert filtered pandas DataFrames into CSV files without modifying the database.

This improvement allows users to retain exact hero names, win rates, appearance counts, and other statistics used during decision-making.

**Verification:** Correct. All three CSV files downloaded successfully from the public website on December 9, 2026.

**Implementation commit:** `74ae287`

**Deployment status:** Live on Render.

The improvement required no additional database permissions, paid services, or changes to the automatic synchronization process. Download functionality was verified, although the CSV contents have not been independently compared against SQL results.
