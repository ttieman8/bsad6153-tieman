# docs/

Your project's written evidence. Each file is described on its week's Canvas page.

| Week | File |
|---|---|
| 1 | `data_dictionary.md`, `baseline_log.md` (template provided) |
| 2 | `schema.md` (ER diagram and access roles), `data_quality.md`, `implementation_brief.md` |
| 3 | `sync_tests.md` |
| 4 | `app_spec.md`, `code_tour.md`, `app_verification.md`, `peer_review.md`, `usage_log.md` (template provided) |
| 5 | `chatbot_rules.md`, `eval_week5.md` |
| 6 | `agent_design.md`, `agent_traces.md`, `user_test.md` |
| 7 | `eval_report.md`, `red_team.md`, `hardening.md`, `audit.md` |
| 8 | `business_case.md` |

Logs are research data: record entries when things happen, and never invent or adjust them.
## Live Application – Milestone 4

**Public website:** https://dota2-analytics-tieman.onrender.com

**Deployment branch:** `milestone-4`

The application is hosted on Render's free tier using Streamlit and Supabase PostgreSQL.

### Dashboard Features

- Hero win rates
- Hero popularity
- Higher-ranked match statistics
- Interactive filters
- Database overview
- Data freshness warnings

### Running Locally

Install the required dependencies:

```bash
pip install -r requirements.txt
```

Configure `APP_DATABASE_URL` and `APP_PASSWORD` in a local `.env` file. Do not commit credentials to GitHub.

Start the application:

```bash
streamlit run app/streamlit_app.py
```

### Security and Hosting

The dashboard uses the restricted `app_reader` database role. Query results are cached for 10 minutes. The assistant section requires password authentication.

Render's free hosting service may sleep during inactivity, so the initial visit may take a minute or longer.

### Data Source and Limitations

Data is provided by OpenDota (https://www.opendota.com/).

The dashboard represents the available database sample. Automatic synchronization reliability remains under investigation, and the application displays a warning when data is stale.
