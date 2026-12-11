# Milestone 6 — Agent Execution Traces

**Student:** Tyler Tieman  
**Project:** Dota 2 Analytics Assistant

## 1. Agent Execution Tests

| Run ID | Task | Outcome | Time | Estimated Cost |
|---|---|---|---|---|
| 8 | Recommend three heroes based on recorded win rates with at least 100 appearances | Success | 9.08 seconds | $0.002070 |
| 9 | Compare Pudge and Sniper using historical win rates and sample sizes | Success | 12.11 seconds | $0.003107 |
| 10 | Analyze personal match history and recommend a counterpick | Correctly declined | 1.45 seconds | $0.000000 |

All three runs were recorded in the Supabase agent_runs table. Successful runs generated pending proposals requiring human review.

## 2. Annotated Execution Trace — Run 7

**Goal:** Recommend three heroes based on recorded win rates with at least 100 appearances.

1. The agent received the user's goal and created an execution record.
2. The data freshness tool checked the latest successful synchronization and identified stale data.
3. The agent selected the hero rankings tool using win rate as the ranking mode, a minimum of 100 appearances, and a limit of three heroes.
4. The database returned Largo, Legion Commander, and Dark Seer as the highest-ranked heroes under those conditions.
5. The agent generated a recommendation using the returned statistics.
6. The application collected evidence IDs and verified that the referenced database records existed.
7. The recommendation was saved as pending proposal #2.
8. The execution trace, token usage, estimated cost, and final status were recorded.

The run completed successfully in 9.35 seconds with an estimated cost of $0.002056.

The agent disclosed that the data was stale and that recorded hero appearances could be incomplete.

## 3. Improvements Based on Execution Traces

### Problem 1: Malformed tool arguments

During run 5, the AI model generated malformed JSON when attempting to provide structured evidence to the proposal-saving tool.

**Change:** Simplified the proposal-saving tool so the model provides recommendation content while Python automatically collects structured evidence from the execution trace.

### Problem 2: Evidence verification permissions

During run 6, evidence verification failed because the agent_writer role lacked the necessary row-level security policies to read existing evidence records.

**Change:** Added read-only row-level security policies for agent_writer on the relevant data tables. Existing restrictions against unauthorized writes were maintained.

### Before and After

| Metric | Before — Run 6 | After — Run 7 |
|---|---|---|
| Status | Failed | Success |
| Execution time | 18.44 seconds | 9.35 seconds |
| Estimated cost | $0.011279 | $0.002056 |
| Proposal saved | No | Yes |
| Evidence verification | Failed | Passed |

Implementation commit: 1ace650.

## 4. Human Review and Security

Proposal #3 was accepted by a human reviewer, and proposal #2 was rejected because of stale data concerns. Both review decisions were recorded in Supabase.

All four required database permission tests passed. The agent cannot delete match data, approve proposals, or insert already accepted proposals. The app_reader role cannot modify proposal content.

A fabricated evidence ID was also tested and correctly rejected.

## 5. Remaining Limitations

The agent uses aggregate historical statistics rather than personalized match history or opponent-specific counterpick data. Evidence verification confirms referenced records exist but does not independently guarantee every numerical claim is correct.

Costs are conservative estimates rather than actual billed charges. Data freshness and incomplete hero appearances remain important limitations.
