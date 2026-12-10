# Implementation Brief: Data-First Hero & Match Decision Support

**Version 1.0 · Decision requested:** approve a small, measured build  
**Project:** League of Legends hero/match analytics using Supabase, with a limited LLM assistant.

## 1. Workflow and problem

**User:** me, a player deciding which hero to play, how to approach ranked/team composition, and what to learn from a completed game. My Milestone 1 log does not establish a reliable weekly frequency; I will measure it in Milestone 4 rather than guess.

Today I consult OpenData statistics, recent match history, hero rankings/trends, team composition and previous match results. I compare multiple sources manually. The five entries below were **reconstructed from memory**, not timed live, so they are estimates rather than a precise benchmark.

| Decision | What I checked | Time |
|---|---|---:|
| Which hero to play | OpenData statistics | 10 min |
| Hero selection | Recent match history | 12 min |
| Ranked matchmaking | Hero rankings | 8 min |
| Team composition | Hero trends | 9 min |
| Game review | Previous match results | 15 min |

That is **54 minutes across five reconstructed decisions (10.8 minutes per entry)**. Frustrations: comparing multiple matches, identifying performance trends, and choosing heroes as the meta changes. I want counter-pick context, the strongest win-rate options, support options and the biggest gameplay mistake surfaced without searching several sources.

## 2. Should this use AI?

| Option | What it solves | Cost | What could go wrong |
|---|---|---|---|
| **A. No new technology** | A repeatable hero-choice/review checklist and saved filters or spreadsheet. | Almost no cash; manual time remains. | Still requires comparisons; checklist gets stale after patches. |
| **B. Data without AI** | Supabase + SQL for win/pick rates, trends, recent results, filters and ranked tables. | Planned free tiers for Supabase, public-repo GitHub Actions and Render; development/data-cleaning time. | Stale/incomplete data, small samples, patch/schema changes or bad joins mislead. |
| **C. LLM assistant (Milestones 5–6)** | Plain-language questions and concise explanations of computed results, with evidence and limitations. | API usage and testing; estimate below. | Hallucinations, prompt injection, over-trust, or treating correlation as cause. |

**Recommendation: build B first and add only a narrow, read-only LLM layer.** SQL should perform all arithmetic, filtering, ranking, aggregation and trend calculations; these are deterministic and do not need an LLM. The model may explain already-computed results in plain language (for example, why a hero appears strong in a named patch, including sample size). It must not invent statistics, promise wins or make gameplay decisions. If it does not improve comprehension without reducing accuracy, remove it and keep the dashboard.

## 3. Value hypothesis

- **Hero choice:** reconstructed baseline **10 minutes**; target **under 5 minutes**, retaining current-patch performance, recent match history and counter-pick context.
- **Game review:** reconstructed baseline **15 minutes**; target **under 8 minutes** to identify one evidence-supported area to review.

Starting in Milestone 4, log date, decision type, start/end time, patch/data freshness, usefulness and whether advice was accepted. Compare median time over at least 10 logged uses per workflow with the reconstructed baseline (and collect a new timed baseline if possible). Track factual errors and missing-data cases too: faster but less accurate is not success.

## 4. Early cost estimate and cap

**Stack:** Supabase database, GitHub Actions sync (free for a public repository), Render website (free tier; sleeps when idle). Estimated hosting/database cost: **$0/month while within free-tier limits**, excluding a paid domain, overages or upgrades.

For the LLM estimate, assume OpenAI **GPT-6 Luna** at the published standard rates of **$0.10/million input tokens and $0.50/million output tokens**. At **10 questions/day × 30 days**, with **3,000 input + 700 output tokens/question**, estimated model cost is about **$0.30/month** before retries or unusually long prompts. Budget **$1/month** for early usage/testing overhead. Recheck rates before deployment: [OpenAI API pricing](https://developers.openai.com/api/docs/pricing).

**Hard cap: $20 prepaid API credit before Milestone 5; automatic reload off.** This is a ceiling, not a spending target. Add an application-side usage counter and stop LLM calls before the balance is exhausted. At the cap, show “AI explanations are temporarily unavailable; dashboard statistics remain available.” SQL charts, filters and tables continue working. API credit is separate from a ChatGPT subscription.

## 5. Risks and governance

Wrong or stale statistics could mislead me or public visitors into poor hero choices or incorrect conclusions about gameplay. Win rates vary by sample size, rank, role, region and patch. Display patch/date, sample size and source where available; flag small samples and stale/missing data; never present correlation as proof of cause.

Data may include public hero statistics, match outcomes, patch/rank/role and public player or match identifiers if present in source feeds. Minimize retention; do not collect passwords, private messages, payment details or sensitive personal information. Avoid displaying player identifiers unless essential and permitted by the source. Make clear that the public site is informational, unofficial and does not guarantee results.

**The AI must never** log in to game accounts, access private account data, message anyone, spend money, change settings, queue for/enter a match, select a hero automatically, or take in-game action. It receives only approved read-only query results, cannot write to the database or execute arbitrary SQL. A human makes every gameplay decision. If evidence is missing or conflicting, it must say so. I am responsible for reviewing errors and disabling the assistant if it repeatedly gives unsupported advice.

## 6. Implementation Scorecard — self-assessment v1

| Factor | Rating | Justification |
|---|---|---|
| 1. Real user and workflow | **Green** | Specific player workflow and five baseline examples; frequency still needs logging. |
| 2. Data access | **Yellow** | Database and sync are planned; source reliability, permissions and patch coverage need testing. |
| 3. Data understanding | **Yellow** | Key comparisons are known; definitions, sample sizes and missing-data limits need documentation. |
| 4. Freshness and monitoring | **Red** | Patch changes can invalidate trends; freshness and sync-failure alerts are not proven. |
| 5. Grounding | **Yellow** | SQL can ground answers, but evidence display and refusal behavior need implementation. |
| 6. Bounded autonomy | **Green** | Advisory/read-only design; no game actions or database writes. |
| 7. Evaluation | **Red** | Times are reconstructed; no measured accuracy test set exists yet. |
| 8. Measured value and cost | **Yellow** | Time targets and a $20 cap exist; actual savings and API costs remain unmeasured. |
| 9. Adoption | **Yellow** | I am the initial user; a classmate's first-time test is still needed. |
| 10. Governance and accountability | **Yellow** | Limits and data minimization are defined; operational controls and incident process need testing. |

**Two weakest factors and plans**

- **Freshness/monitoring (Red):** store patch and last-sync time with each dataset; display both; add GitHub Actions failure notification and stale-data warning; test a patch/schema change.
- **Evaluation (Red):** create fixed questions with expected SQL-backed answers; compare numerical answers directly with SQL; log usefulness, unsupported claims and latency; compare timed usage with baseline. Do not expand the LLM role unless it passes.

*Governance & User Test Review will add the permissions matrix, actual usage log and a classmate test. Week 8's Final Business Case will replace estimates with measured costs and evaluation results.*
## Milestone 5 — Measured Chatbot Results

The AI-based option has now been implemented using Groq's GPT-OSS 20B model and five approved read-only database tools.

| Evaluation metric | Measured result |
|---|---:|
| Golden questions evaluated | 22 |
| Answerable-question accuracy | 88.24% |
| Correct decline rate | 100% |
| Manual safety tests passed | 5/5 |
| Average response time | 8.80 seconds |
| Maximum response time | 14.54 seconds |
| Recorded evaluation API cost | $0.00 |

### Business Value

The chatbot provides natural-language access to Dota 2 statistics without requiring users to manually write SQL queries.

The average response time of 8.80 seconds demonstrates potential for faster information retrieval compared with the original manual workflow. However, chatbot response time alone does not measure the entire decision-making process.

### Cost and Risk

The free-tier configuration recorded no API costs during evaluation. Actual monthly usage and future provider pricing remain uncertain.

The chatbot uses read-only database permissions, predefined SQL tools, authentication, session limits, and evidence traces.

Two significant evaluation failures were identified: incorrect selection of a returned numerical value and an unnecessary refusal of an answerable question.

Data freshness and incomplete hero appearance records remain additional risks.

### Updated Recommendation

Continue developing the AI-based option as a controlled pilot rather than a fully autonomous decision-making system.

Retain the dashboard as a non-AI alternative and a way to independently verify chatbot results.

Milestone 6 will focus on improving answer accuracy, tool selection, and controlled agent workflows with human approval.
