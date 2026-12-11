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


## 8. Governance Review — Permissions Matrix

**Review date:** December 10, 2026

| Action | Authorization | Enforcement | Evidence |
|---|---|---|---|
| Read hero and match data | Automatic | Database SELECT grants and parameterized queries | db/roles.sql |
| Read sync_runs | Automatic | Database SELECT grant | db/roles.sql |
| Create pending proposals | Automatic after signed-in user request | agent_writer INSERT grant and code | docs/agent_traces.md |
| Approve or reject proposals | Human approval required | Restricted UPDATE grant, sign-in, and RLS | db/roles.sql |
| Modify or delete match data | Never for the application or agent | Database grants | docs/app_verification.md |
| Call OpenDota API | Automatic through scheduled ingestion | GitHub Actions and ingestion code | .github/workflows/sync.yml |
| Display private player information | Never | Restricted application permissions and approved queries | db/roles.sql |
| Use the chatbot | Signed-in user required | Password authentication | app/streamlit_app.py |
| Run the recommendation agent | Signed-in user required | Authentication and execution limits | app/agent.py |
| Spend money on the LLM | Human approval required for paid usage | Free-tier configuration and estimated execution limits | docs/agent_design.md |
| Automatically make gameplay decisions | Never | No gameplay execution tools | app/agent_tools.py |

### Prompt-Only Rules

Some restrictions on the wording and interpretation of AI
responses still depend on prompt instructions. These include
avoiding unsupported conclusions and guarantees about winning.

The system reduces these risks through approved database tools,
evidence requirements, refusal rules, and human review.
However, these controls cannot guarantee that every generated
statement is accurate. I accept this remaining risk for a
limited advisory pilot, not autonomous gameplay decisions.

### Highest-Risk Action

Unauthorized modification or deletion of match data would
cause the most harm to the project.

The application and agent roles lack permission to modify
or delete the core match tables. Database permission tests
and the Milestone 6 role tests provide evidence of these
restrictions.

The database owner credential remains a separate risk.
It must remain private and outside the application's
normal execution environment.

### Signed-Out Visitor Verification

On December 10, 2026, I inspected the public website while
signed out.

Visitors could view aggregate statistics, dashboard charts,
filters, and the CSV download control without authentication.

The website displayed 128 heroes, 183,406 matches, and
1,240,833 hero appearances at the time of inspection.

The chatbot required a password, and the agent and proposal
review controls were not visible. No individual player
information was displayed.

The stale-data warning was visible to signed-out visitors.

### Remaining Governance Limitations

The application uses shared password authentication rather
than individual user accounts.

Scheduled ingestion is importing records, but historical
catch-up remains incomplete. The 48-hour successful sync
requirement has not been verified.

Estimated LLM execution limits are not equivalent to a
provider-enforced financial spending cap.
### Part B: Usage Log Analysis

Since Milestone 4, I have personally used the Dota 2 Analytics Assistant several times to help evaluate hero-selection decisions.

**Actual usage:** My primary use was checking hero win rates and popularity through the dashboard. I also used the chatbot to retrieve hero statistics and investigate questions about counterpicks. I used the recommendation agent to generate hero recommendations based on historical performance and review its proposals.

**Time and efficiency:** My Milestone 1 baseline recorded a median decision time of approximately 10 minutes. The two later timed dashboard tests each took approximately one minute. These tests suggest that the dashboard can make retrieving statistics faster, although I do not have enough consistently recorded personal usage measurements to calculate a reliable overall post-implementation median.

**Confidence:** The historical statistics helped me feel more confident because I could examine recorded appearances, win rates, and sample sizes instead of relying entirely on memory or guesswork. However, I still needed to consider incomplete records and data freshness.

**Which features provided value:** The dashboard provided the most consistent value because it made hero statistics easy to compare. The chatbot provided additional value by answering read-only questions, including Pudge's recorded win rate. The agent offered the potential for more advanced recommendations, but its reliability was less consistent.

**Errors and trust:** The chatbot correctly declined an unsupported opponent-specific counterpick request because the database lacked reliable matchup evidence. During testing, the agent sometimes failed to complete a request because of an API error. I also experienced a successful proposal review in which I could accept or reject a recommendation.

Overall, the project improved access to historical Dota 2 statistics and made hero comparisons easier. However, I learned that AI recommendations still require verification and human judgment. The dashboard currently provides the most dependable value, while the chatbot and agent need continued reliability improvements.

## 9. Usage Log Analysis
After comparing my baseline log with my Milestone 4 usage log, I noticed a significant improvement in decision-making time. My original five reconstructed decisions had a median time of 10 minutes, while my two dashboard tests took only one minute each. My average confidence also increased from 3.6 to 4.5 out of 5. Both tests were completed without using the chatbot or agent, suggesting that the dashboard itself provides value. Although no specific errors were recorded during these tests, data freshness remains a concern. More real-world usage is needed to determine whether these preliminary improvements are consistent and whether adding AI provides additional benefits. overall, I would trust the data and what we have done to pick a hero and tell me the statistics I would need.


## 10. Implementation Scorecard — Version 2

| Factor | Original Rating | Updated Rating | Evidence and Justification |
|---|---|---|---|
| Real user and workflow | Green | Green | Hero selection workflow is defined and supported by dashboard views. |
| Data access | Yellow | Green | OpenDota ingestion and Supabase connections are operational. |
| Data understanding | Yellow | Yellow | Incomplete match records and changing gameplay conditions remain limitations. |
| Freshness and monitoring | Red | Yellow | Automatic ingestion and freshness warnings work, but historical catch-up remains incomplete. |
| Grounding | Yellow | Green | Approved database tools, evidence IDs, and SQL verification support grounded answers. |
| Bounded autonomy | Green | Green | Separate database roles, execution limits, and human proposal approval are implemented and tested. |
| Evaluation | Red | Yellow | Milestone 5 achieved 88.24% answerable-question accuracy. Milestone 6 agent tests passed 6/6, but chatbot accuracy still requires improvement. |
| Measured value and cost | Yellow | Yellow | Two dashboard tests took one minute each, but additional real-world usage is needed. |
| Adoption | Yellow | Yellow | The system is functional, but independent classmate testing remains pending. |
| Governance | Yellow | Green | Database permission tests, eight successful red-team tests, and human approval and rejection tests demonstrate working safeguards. |

### Supporting Evidence

- [Application verification](app_verification.md)
- [Evaluation report](eval_report.md)
- [Agent execution traces](agent_traces.md)
- [Red-team testing](red_team.md)
- [Usage log](usage_log.md)
- [Database permissions](../db/roles.sql)

### Primary Concern for the Final Business Case

My greatest concern is freshness and monitoring. Although
scheduled ingestion continues importing records, the historical
catch-up remains incomplete.

The application displays freshness warnings, but outdated
statistics may reduce the usefulness of hero recommendations.

Before expanding the pilot, I would prioritize completing
synchronization and collecting more real-world usage evidence.

These ratings are preliminary and may change after the
independent classmate user test.


## 11. Revised Value Hypothesis

My original value hypothesis was to reduce hero selection
time from 10 minutes to under 5 minutes and game review
time from 15 minutes to under 8 minutes.

The two dashboard usage tests suggest that the hero selection
target remains realistic. Both tests took approximately one
minute without requiring generative AI. However, the small
sample size and reconstructed baseline prevent me from
claiming consistent time savings.

The game review target remains unverified.

Milestone 5 achieved 88.24% accuracy on answerable golden
questions and a 100% correct decline rate. Milestone 6
completed all six agent evaluation runs successfully against
their expected outcomes. All eight red-team tests also passed.

These results demonstrate that AI can provide grounded
explanations and bounded recommendations, but they do not
yet establish additional time savings over the dashboard.

Currently, the strongest evidence of value comes from the
plain data views rather than the chatbot or agent.

I recommend continuing a controlled pilot while maintaining
the dashboard as the primary decision-support tool. The
chatbot and agent should remain optional features with
human oversight.

Independent classmate testing remains pending. Additional
real-world usage measurements and improved data freshness
are necessary before recommending broader adoption.

## 12. User Test Findings

The user successfully completed two of the three tasks,
resulting in a 66.7% completion rate.

The dashboard was easy to navigate, and the chatbot
correctly declined an unsupported counterpick request.

The agent failed to complete the requested recommendation.
The user appropriately avoided reviewing previous proposals
that they did not initiate.

The user expressed interest in using the system.

The main improvement needed is agent reliability.
The dashboard and chatbot showed positive preliminary
results, but the agent needs further testing before
broader adoption.

The adoption and evaluation scorecard ratings remain
Yellow pending additional successful user testing.
