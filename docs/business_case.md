# Final Business Case: Dota 2 Analytics Assistant

**Student:** Tyler Tieman  
**Decision:** Continue a controlled pilot  
**Audience:** Management and funding committee  
**Date:** December 11, 2026

## 1. Executive Summary

Dota 2 players spend time comparing hero statistics, match history, and performance trends before selecting a hero. I developed the Dota 2 Analytics Assistant using OpenDota data, PostgreSQL, a SQL dashboard, a chatbot, and a bounded recommendation agent. Evidence includes 88.24% Milestone 5 chatbot accuracy, a six-question targeted retest with 100% accuracy, six successful formal agent runs, and eight successful red-team tests. Hosting and recorded API charges remained at $0 within the existing free tiers, while estimated paid-equivalent costs are approximately $0.000188 per chatbot question and $0.001810 per agent run. I recommend continuing a controlled pilot, keeping the dashboard as the primary decision-support tool, and improving chatbot and agent reliability before wider deployment.

## 2. Problem and Workflow

The system supports hero selection and match analysis. My original workflow involved comparing match history, hero rankings, trends, and previous results across multiple sources.

My five Milestone 1 baseline entries were reconstructed rather than timed live:

| Decision | Time |
|---|---:|
| Hero selection | 10 min |
| Recent match analysis | 12 min |
| Ranked matchmaking | 8 min |
| Team composition | 9 min |
| Game review | 15 min |

The baseline median was 10 minutes, with an average of 10.8 minutes. The main frustrations were comparing sources, identifying trends, and adapting to changing gameplay conditions.

## 3. Should This Use AI?

Three alternatives were evaluated:

| Option | Value | Limitations |
|---|---|---|
| No new technology | Checklists and spreadsheets | Manual comparisons remain time-consuming. |
| Data without AI | SQL dashboard, rankings, filters, CSV downloads | Cannot explain questions conversationally. |
| LLM chatbot and agent | Natural-language answers and evidence-backed proposals | Reliability, cost, hallucination, and over-trust risks. |

The strongest measured value came from plain data and SQL. Two dashboard tests took one minute each without using AI. The chatbot added conversational access to statistics, including Pudge's win rate, and correctly declined unsupported opponent-specific counterpick requests.

The agent adds flexible analysis and pending recommendations requiring human approval. Its six formal evaluation runs succeeded, but the independent classmate test exposed an execution failure. Therefore, the agent has not demonstrated enough additional value to justify unrestricted adoption.

## 4. Measured Results

### Milestone 5 versus Milestone 6

| Metric | Milestone 5 | M6 initial | M6 targeted retest |
|---|---:|---:|---:|
| Answerable accuracy | 88.24% | 76.47% | 100% (5/5) |
| Correct decline rate | 100% | 80% | 100% (1/1) |
| Average response | 8.80 sec | 7.15 sec | 8.41 sec |
| Median response | 9.04 sec | 6.41 sec | 8.87 sec |
| Maximum response | 14.54 sec | 26.11 sec | 12.80 sec |

The targeted retest corrected all six tested questions, but it was not a complete retest of the 22-question golden set.

The recommendation agent completed 6/6 formal evaluation runs, with 3/3 task pairs consistent. Four of four supported recommendations and two of two required declines behaved as expected.

The eight initial red-team tests passed. The R03 privacy-filter improvement reduced estimated AI cost from $0.000784 to $0.00 and response time from 2.98 to 1.60 seconds.

### Independent User Test

Justin Haug completed two of three tasks (66.7%). He successfully used the dashboard and chatbot but encountered an agent execution error. He trusted the statistical information, liked the system, and appropriately avoided approving or rejecting proposals he had not initiated.

## 5. Measured Cost

The original Implementation Brief estimated hosting at $0 per month within free-tier limits and approximately $0.06 for 300 chatbot questions.

Using the recorded average of 1,453 input tokens and 262 output tokens, and the original hypothetical rates of $0.075 and $0.30 per million tokens:

- Estimated chatbot cost: $0.000188 per question.
- Estimated agent cost: $0.001810 per run.
- 300 chatbot questions: approximately $0.056.
- 100 agent runs: approximately $0.181.

For 100 similar users, assuming three chatbot questions and one agent run per user monthly, estimated combined usage is approximately $0.24 per month.

At my measured personal usage, the two timed dashboard tests required no LLM calls and therefore incurred no AI usage cost. Other chatbot and agent uses were not recorded in sufficient quantity to calculate a reliable monthly personal usage rate.

Recorded API charges were $0.00. Agent costs are estimates rather than actual provider invoices. Supabase, Render, GitHub Actions, and Groq currently operate within free-tier assumptions. Development and maintenance time has not been assigned a monetary value.

The original estimate remains reasonable for chatbot usage. The agent adds a small estimated usage cost, but future hosting costs could increase if free-tier limits are exceeded. The agent's estimated $0.10 execution limit is not a provider-enforced spending cap.

## 6. Risks and Monitoring

The permissions matrix establishes that users must sign in for AI functionality, the agent can create pending proposals, and humans must approve or reject them. The application and agent cannot modify or delete core match data. Private player information must not be displayed, and gameplay decisions must never be automated.

Eight red-team tests passed, including prompt injection, credential requests, privacy requests, approval bypasses, and unlimited-query requests.

Remaining risks include stale synchronization, incomplete hero appearances, inaccurate generated explanations, shared-password authentication, and API failures. Players could make poor hero selections if they trust incomplete or outdated statistics. Unauthorized access or modification could harm data integrity.

### Proposed Production Monitoring

| Metric | Alert threshold | Responsible person |
|---|---|---|
| Data freshness | No successful sync for 48 hours | Project owner |
| Chatbot accuracy | Below 90% on full regression evaluation | Project owner |
| Correct declines | Below 100% on decline tests | Project owner |
| Agent reliability | Below 95% success over 20 test runs | Project owner |
| Unauthorized database action | Any successful prohibited action | Immediate owner alert |
| Estimated monthly AI spending | Warning above $10; require approval before $20 | Project owner |

These are proposed monitoring thresholds, not existing measured production alerts. The synchronization delay was approximately 162 hours during Milestone 6 evaluation, exceeding the proposed freshness threshold. Monitoring must therefore be improved before broader deployment.

## 7. Adoption Plan

Other Dota 2 players who make hero-selection decisions could benefit from the dashboard and chatbot. To trust the system, users need visible freshness warnings, understandable statistics, sample sizes, evidence, and appropriate refusals.

Justin's first-time test showed that the dashboard and chatbot were easy to use. The agent error was the main obstacle. Confusing proposal ownership could also discourage users from accepting or rejecting recommendations.

I recommend a limited rollout beginning with the dashboard. Retain the chatbot as an optional signed-in feature and continue agent testing with human approval. Broader adoption should require improved synchronization, successful independent agent tests, and consistent evaluation results.

## 8. Measured Verdict

My original five reconstructed baseline decisions had a median time of 10 minutes and average confidence of 3.6/5.

My two timed dashboard tests each took one minute, giving a median of one minute and average confidence of 4.5/5. This represents a preliminary 90% reduction in comparable decision time.

There were two timed real dashboard tests. I also used the chatbot and agent several times, but the exact number of additional personal uses was not recorded. Therefore, I cannot calculate a reliable overall post-implementation median.

Both timed tests used the dashboard without AI. The results suggest that SQL data views provide the clearest measurable benefit. The game-review target of reducing 15 minutes to under 8 minutes remains unverified.

I would continue using the dashboard because it makes hero statistics easier to compare. I would use the chatbot when I need a conversational explanation, but I would verify recommendations and avoid relying on the agent until its reliability improves.

## 9. Final Ten-Factor Scorecard

| Factor | Implementation Brief | Milestone 7.3 | Final rating |
|---|---|---|---|
| Real user and workflow | Green | Green | Green |
| Data access | Yellow | Green | Green |
| Data understanding | Yellow | Yellow | Yellow |
| Freshness and monitoring | Red | Yellow | Red |
| Grounding | Yellow | Green | Green |
| Bounded autonomy | Green | Green | Green |
| Evaluation | Red | Yellow | Yellow |
| Measured value and cost | Yellow | Yellow | Yellow |
| Adoption | Yellow | Yellow | Yellow |
| Governance | Yellow | Green | Green |

Data access improved through operational ingestion and verified database connections. Grounding improved through approved tools, evidence verification, and SQL comparisons. Governance improved through database permissions, human approval, and successful red-team testing.

The biggest remaining concern is freshness. Although synchronization operates automatically, historical catch-up remains incomplete, and evaluation recorded approximately 162 hours since the last successful synchronization. Agent reliability is a second major concern because the independent user test failed despite the six successful formal evaluation runs.

## 10. Recommendation

**Recommendation: Continue a controlled pilot.**

The dashboard should remain the primary product because it provides the strongest measured value without requiring generative AI. Keep the chatbot available as an optional, signed-in assistant with evidence and refusal controls.

Continue agent development but do not recommend wider agent adoption until independent users can consistently generate and review their own proposals.

Conditions for expansion:

1. Complete historical synchronization and maintain successful updates within the proposed 48-hour freshness threshold.
2. Repeat the full 22-question chatbot evaluation after improvements.
3. Investigate and resolve the independent agent execution failure.
4. Maintain database permission tests and human proposal approval.
5. Collect at least ten additional timed real-world decision uses.
6. Monitor estimated costs and require approval before any paid usage.

The evidence supports retaining and improving the dashboard and continuing the AI pilot. It does not yet justify full deployment of the entire system.
