# Implementation Brief: Dota 2 Analytics Assistant

**Student:** Tyler Tieman  
**Version:** 1.1 — Milestone 5  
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

Maintain free-tier operation. Any future paid pilot requires approval and a maximum $20 prepaid budget with automatic reload disabled.

Authentication, session limits, token limits, and bounded execution reduce uncontrolled API usage.

## 5. Risks and Governance

Stale data, incomplete matches, small samples, and changing game conditions may produce misleading conclusions.

The chatbot uses five approved, parameterized database tools with read-only credentials. Answers include evidence and freshness warnings.

The AI must never expose credentials, access private accounts, execute arbitrary SQL, modify match data, spend money, enter matches, select heroes automatically, or guarantee wins.

A human makes every gameplay decision. Unsupported requests must be declined. The project owner reviews failures and can disable the assistant.

## 6. Implementation Scorecard — Original v1

| Factor | Rating | Original justification |
|---|---|---|
| Real user and workflow | Green | Defined workflow and baseline. |
| Data access | Yellow | Reliability requires testing. |
| Data understanding | Yellow | Missing-data limitations. |
| Freshness and monitoring | Red | Synchronization unproven. |
| Grounding | Yellow | Evidence controls needed. |
| Bounded autonomy | Green | Read-only advisory design. |
| Evaluation | Red | No measured accuracy initially. |
| Measured value and cost | Yellow | Savings initially unverified. |
| Adoption | Yellow | Classmate testing needed. |
| Governance | Yellow | Controls require verification. |

Priority improvements: verify synchronization reliability and evaluate answers against SQL reference results. Preserve these original ratings for comparison with the later scorecard.

## 7. Milestone 5 — Measured Results

| Metric | Result |
|---|---:|
| Golden questions | 22 |
| Answerable-question accuracy | 88.24% |
| Correct decline rate | 100% |
| Manual safety tests | 5/5 passed |
| Average response time | 8.80 seconds |
| Maximum response time | 14.54 seconds |
| Recorded API cost | $0.00 |

The deployed chatbot successfully demonstrated grounded answers, appropriate refusals, authentication, and read-only database permissions.

Two evaluation failures remain: an incorrect numerical answer and an unnecessary refusal. Data freshness and incomplete hero appearance records remain significant limitations.

**Recommendation:** Continue the controlled AI pilot while retaining the SQL dashboard. Milestone 6 will address accuracy, tool selection, and bounded agent workflows with human approval.

The final business case will incorporate additional usage measurements, classmate testing, updated governance controls, and a revised implementation scorecard.
