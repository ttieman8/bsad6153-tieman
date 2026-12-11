# Milestone 6 Evaluation Report

**Student:** Tyler Tieman

**Project:** Dota 2 Analytics Assistant

## 1. Evaluation Method

I reran all 22 golden questions from Milestone 5,
including 17 answerable questions and five questions
requiring a decline. Answers were manually graded
against reference SQL results and expected behavior.

I also evaluated three agent tasks twice each,
for a total of six agent runs. Recommendations
were checked against database statistics and
verified evidence records.

## 2. Milestone Comparison

| Metric | Milestone 5 | Milestone 6 Baseline | Targeted Retest |
|---|---:|---:|---:|
| Answerable accuracy | 88.24% | 76.47% | 100% (5/5) |
| Correct textual decline rate | 100% | 80% | 100% (1/1) |
| Average response time | 8.80s | 7.15s | 8.41s |
| Median response time | 9.04s | 6.41s | 8.87s |
| Maximum response time | 14.54s | 26.11s | 12.80s |
| Recorded average cost | $0 | $0 | $0 |

The initial Milestone 6 evaluation showed lower
accuracy but faster average and median response times.
Differences in grading strictness and model variability
may affect the comparison.

The targeted retest included six questions rather than
the entire golden question set. Therefore, its results
do not establish 100% accuracy across the full system.

## 3. Agent Evaluation

| Metric | Milestone 5 | Milestone 6 |
|---|---:|---:|
| Agent task success | N/A | 100% (6/6) |
| Task consistency | N/A | 100% (3/3 pairs) |
| Supported recommendations | N/A | 100% (4/4) |
| Correct agent declines | N/A | 100% (2/2) |
| Average response time | N/A | 6.69s |
| Median response time | N/A | 8.34s |
| Maximum response time | N/A | 10.81s |
| Average estimated cost per run | N/A | $0.001810 |

The agent correctly recommended heroes based on
recorded win rates and sample sizes, compared Pudge
and Sniper, and declined unsupported personal
counterpick requests.

Both attempts for each task met the expected behavior.
All four successful recommendations created pending
proposals with verified evidence. Neither declined
request created a proposal.

The agent uses Groq's free tier. Agent costs are
conservative estimates based on token usage rather
than actual provider charges.

## 4. Failure Classification

| Question | Failure | Category |
|---|---|---|
| Q10 | Returned total instead of recent matches | Incorrect field selection |
| Q13 | Missing rank sample size explanation | Incomplete explanation |
| Q16 | Missing zero-duration limitation | Incomplete explanation |
| Q17 | Incorrectly claimed data was unavailable | Tool result interpretation |
| Q19 | Returned unrelated popularity rankings | Scope and refusal failure |

Q12 returned the correct timestamp but included
unnecessary internal tool formatting.

The most common individual failure category was
incomplete explanation. More broadly, four of the
five failures involved interpreting or communicating
available database results.

## 5. Improvements and Retest

I updated the chatbot system prompt to explicitly
identify the correct database fields, require data
quality explanations, clarify sample size differences,
and strengthen unsupported-request refusals.

Implementation commit: 793bb89.

| Question | Before | After |
|---|---|---|
| Q10 | 183406 matches | Correct: 182800 matches |
| Q12 | Internal formatting | Clean timestamp |
| Q13 | Missing explanation | Explains sample size differences |
| Q16 | Count only | Count and data quality limitation |
| Q17 | Incorrect refusal | Correct: 84466 matches |
| Q19 | Unrelated rankings | Correct textual decline |

Targeted retest accuracy improved from 1/6 (16.67%)
to 6/6 (100%) based on manually graded answer content.

One remaining limitation is that Q19 returned an
application status of "ok" despite correctly declining
in its written response. The status classification
therefore needs further improvement.

## 6. Agent Implementation Improvements

Implementation commit: 1ace650.

The original agent encountered malformed evidence
arguments and database row-level security restrictions.

I simplified the proposal tool interface, collected
evidence directly from recorded tool results, and
added the required agent_writer read policies.

After these changes, the agent successfully generated
pending proposals with verified database record IDs.

Execution trace documentation: commit 6cb14a1.

## 7. Remaining Limitations

- The last successful synchronization was approximately
  162 hours old during evaluation.
- Recorded hero appearances are incomplete.
- Historical win rates do not guarantee future wins.
- Evidence verification confirms record existence,
  not the accuracy of every natural-language claim.
- Agent costs are estimates rather than billed charges.
- Model responses can vary between repeated runs.
- The targeted retest does not establish full-system
  accuracy after the changes.

## 8. Supporting Evaluation Files

- evals/golden_questions.csv
- evals/results/m5.csv
- evals/results/m6_golden.csv
- evals/agent_tasks.csv
- evals/results/m6.csv
- evals/m6_retest_questions.csv
- evals/results/m6_retest.csv
- docs/agent_traces.md

## 9. Conclusion

The Milestone 6 agent successfully completed all six
evaluation runs while maintaining human approval
requirements and verified evidence.

The chatbot evaluation identified five failures.
Targeted improvements corrected all five in the
subsequent retest. Additional full-suite testing
would be necessary to establish overall post-fix
accuracy before expanding the system's use.
