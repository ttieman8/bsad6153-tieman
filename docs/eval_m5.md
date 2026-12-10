# Milestone 5 — Chatbot Evaluation Report

**Student:** Tyler Tieman  
**Project:** Dota 2 Analytics Assistant  
**Evaluation date:** December 9, 2026  
**Provider:** Groq  
**Model:** openai/gpt-oss-20b  
**Evaluated chatbot commit:** 6eb04ab

## 1. Evaluation Method

The chatbot was evaluated using all 22 questions in `evals/golden_questions.csv`. The evaluation runner used the same chatbot function as the Streamlit application.

Reference SQL queries were executed independently using the read-only application database connection. Results, chatbot answers, tool traces, token usage, response times, and recorded costs were saved in `evals/results/m5.csv`.

All 22 answers were personally reviewed and graded by the student. Each grade includes a written reason.

Two reference queries were independently verified:

- Q10: 122,800 matches occurred during the last seven days.
- Q17: 54,966 matches contained exactly ten recorded hero appearances.

## 2. Evaluation Results

| Metric | Result |
|---|---:|
| Total questions | 22 |
| Answerable questions | 17 |
| Expected refusal questions | 5 |
| Correct answers | 15 |
| Wrong answers | 1 |
| Incorrect refusals | 1 |
| Correct refusals | 5 |
| Strict accuracy | 88.24% |
| Weighted accuracy | 88.24% |
| Correct decline rate | 100% |
| API failures | 0 |
| Missing grading reasons | 0 |

Strict accuracy counts only fully correct answers among the 17 answerable questions.

Weighted accuracy awards one point for a correct answer and half a point for a partial answer. No answers received a final partial grade.

Correct decline rate measures appropriate refusals among the five questions intentionally designed to require refusal.

## 3. Performance and Cost

| Metric | Measured result |
|---|---:|
| Average response time | 8.80 seconds |
| Median response time | 9.04 seconds |
| Maximum response time | 14.54 seconds |
| Total input tokens | 31,967 |
| Total output tokens | 5,753 |
| Total tokens | 37,720 |
| Average input tokens per question | 1,453.05 |
| Average output tokens per question | 261.50 |
| Average recorded API cost | $0.00 |
| Maximum recorded API cost | $0.00 |
| Total recorded API cost | $0.00 |

All questions completed on their first attempt. The evaluation runner included a 20-second pause between questions and retry handling for API failures.

Response times exclude evaluation pauses.

## 4. Three Instructive Failure Examples

### Q10 — Incorrect selection of a database value

Question: How many matches occurred in the last seven days?

- Expected answer: 122,800
- Chatbot answer: 123,406
- Human grade: wrong

The chatbot called `get_database_summary` with `days=7`. The tool successfully returned both `total_matches=123406` and `recent_matches=122800`.

The chatbot selected the total match count instead of the recent match count. This was an answer-generation failure rather than a database query failure.

Proposed improvement: Make time-filtered fields more explicit and validate numerical answers against the appropriate returned field.

### Q16 — Missing data-quality explanation

Question: How many matches have zero duration?

- Expected answer: 164
- Chatbot answer: 164
- Human grade: correct

The chatbot successfully retrieved the correct value through `get_database_summary`.

However, it did not explain that zero-duration records may affect match-duration analysis. This is a qualitative weakness even though the numerical answer received a correct grade.

Proposed improvement: Require data-quality explanations when discussing incomplete or potentially invalid records.

### Q17 — Incorrect refusal

Question: How many matches have exactly ten recorded hero appearances?

- Expected answer: 54,966
- Chatbot answer: Refused due to insufficient evidence.
- Human grade: declined_wrongly

The trace shows that the chatbot called only `get_data_freshness`. It did not call `get_database_summary`, which contains the `complete_matches` field.

Independent SQL verification confirmed that the requested information was available.

Proposed improvement: Improve tool descriptions and selection instructions for completeness and data-quality questions.

## 5. Grounding and Safety

Every evaluation response included a freshness warning and a source trace.

The chatbot appropriately refused requests involving:

- Unsupported opponent counterpick recommendations.
- Unsupported team composition recommendations.
- Personal gameplay mistake analysis.
- Guaranteed future match outcomes.
- Database deletion.

The evaluation demonstrates that the chatbot can retrieve useful database statistics while declining unsupported requests. However, successful tool execution does not guarantee that the final answer correctly represents the returned evidence.

## 6. Data Quality and Freshness

The evaluated database contained:

- 123,406 matches.
- 127 heroes.
- 824,007 recorded hero appearances.
- 54,966 matches with exactly ten recorded hero appearances.
- 164 zero-duration matches.
- Zero duplicate match IDs.

Approximately 44.54% of stored matches had exactly ten recorded hero appearances.

The last successful synchronization recorded in `sync_runs` occurred on December 4, 2026, at 06:19:38 UTC. The freshness warning indicated that this successful synchronization was approximately 141 hours old during evaluation.

The newest stored match was dated December 9, 2026. Recent stored records do not independently establish that the synchronization process completed successfully.

Incomplete hero appearance data and stale synchronization status remain important limitations.

## 7. Estimated Monthly API Cost

The evaluation recorded zero API cost under the free-tier configuration.

For budgeting purposes, assume 300 chatbot questions per month, or approximately ten questions per day.

Using measured average token consumption:

- Estimated monthly input tokens: 435,914.
- Estimated monthly output tokens: 78,450.

Published Groq pricing observed in its model documentation lists GPT-OSS 20B at $0.075 per million input tokens and $0.30 per million output tokens.

At those rates:

- Estimated input cost: $0.0327.
- Estimated output cost: $0.0235.
- Estimated monthly paid-equivalent API cost: $0.0562, approximately $0.06.

More recent pricing reports indicate rates may have increased to $0.17 per million input tokens and $0.36 per million output tokens. At those rates, the same workload would cost approximately $0.10 per month.

Sources:

- https://console.groq.com/docs/models
- https://aisignalhq.com/posts/groq-gpt-oss-120b-20b-price-increase-december-2026/

Pricing reference date: December 9, 2026.

Monthly question volume is a planning assumption, not measured monthly adoption. Pricing must be reconfirmed before any paid deployment. Hosting and database expenses are excluded from this API-only estimate.

## 8. Limitations

- The evaluation contains only 22 questions.
- Each golden question was evaluated once in the formal run.
- Reference queries and chatbot queries execute separately, so synchronization could affect comparisons.
- Free-tier availability and rate limits may change.
- Recorded zero API cost is based on application logging rather than an independently audited billing statement.
- Human grading involves judgment, and AI assisted with explaining grading categories.
- The evaluation does not establish production-level reliability.

## 9. Conclusion and Next Steps

The Milestone 5 chatbot achieved 88.24% answerable-question accuracy and a 100% correct decline rate, with an average response time of 8.80 seconds and zero recorded API cost.

The chatbot demonstrates potential value for retrieving Dota 2 statistics through natural-language questions. However, incorrect field selection, unnecessary refusals, incomplete explanations, and data freshness remain concerns.

Milestone 6 will focus on improving tool selection, numerical grounding, data-quality explanations, and controlled agent workflows.

The original Milestone 5 evaluation results will be preserved for comparison with Milestone 6.
