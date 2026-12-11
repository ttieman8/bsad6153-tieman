# Implementation Brief: Dota 2 Analytics Assistant

**Student:** Tyler Tieman  
**Version:** 1.2 — Milestone 7.3  
**Decision requested:** Continue a controlled AI pilot.

## 1. Workflow and Problem

The project supports hero selection and match analysis using OpenDota statistics. Currently, I manually compare match history, hero rankings, trends, and previous results.

My Milestone 1 baseline contains five reconstructed estimates rather than live measurements.

| Decision | Time |
|---|---:|
| Hero selection | 10 min |
| Recent match analysis | 12 min |
| Ranked matchmaking | 8 min |
| Team composition | 9 min |
| Game review | 15 min |

Total: 54 minutes. Mean: 10.8 minutes. Median: 10 minutes.

The main frustrations are comparing multiple sources, identifying trends, and selecting heroes as the meta changes. Weekly usage frequency remains unverified.

## 2. Should This Use AI?

| Option | Benefits | Cost and Risk |
|---|---|---|
| A. No new technology | Checklist, spreadsheet, saved filters | Minimal cost; manual comparisons remain. |
| B. Data without AI | SQL dashboard with rankings, filters, and statistics | Free-tier hosting; stale or incomplete data may mislead. |
| C. AI assistant | Natural-language questions and evidence-based explanations | API usage, hallucinations, prompt injection, and over-trust. |

Build B first and add C as a narrow, read-only assistant. SQL performs calculations and rankings; AI explains the results. Retain the dashboard if AI does not demonstrate sufficient value.

## 3. Value Hypothesis

- Hero selection: reduce baseline time from 10 minutes to under 5 minutes.
- Game review: reduce baseline time from 15 minutes to under 8 minutes.

Two preliminary Milestone 4 dashboard uses took approximately one minute each. More observations are needed before establishing reliable savings.

Target at least ten logged uses per workflow. Measure decision time, usefulness, accuracy, confidence, and missing-data cases.

## 4. Cost and Spending Controls

The system uses Supabase, GitHub Actions, Render Free, and Groq Free with GPT-OSS 20B.

Estimated hosting cost is $0/month within free-tier limits. The Milestone 5 evaluation recorded $0.00 in API costs.

Measured average token usage was approximately 1,453 input and 262 output tokens per question. At 300 monthly questions, the hypothetical paid equivalent is approximately $0.06/month using published rates of $0.075 and $0.30 per million input and output tokens, respectively.

Maintain free-tier operation. Any future paid
