# Milestone 6: Agent Design

**Student:** Tyler Tieman

## Task

Analyze recorded Dota 2 hero statistics and generate an evidence-backed hero selection recommendation based on win rates, popularity, sample sizes, and recent performance.

## Trigger

A signed-in user clicks the Run Agent button and selects an analysis goal.

## Output

A pending proposal containing recommended heroes, supporting statistics, database evidence, and relevant limitations.

A human reviewer must accept or reject the proposal.

## Stop Conditions

- Maximum AI steps: 8.
- Maximum estimated cost per run: $0.10.
- Timeout: 90 seconds.
- Maximum completion tokens per API call: 1500.
- Stop when sufficient evidence supports a proposal.
- Decline unsupported requests.
- Reject proposals containing invalid database record IDs.

The application uses the Groq free tier without a payment card.

## Should This Be an Agent?

An agent is appropriate because its next analytical step depends on the evidence returned by previous tools. It checks data freshness, examines hero rankings and sample sizes, and may retrieve individual hero statistics or compare alternatives.

A fixed SQL dashboard would be simpler for standard rankings, but an agent provides flexibility for different analysis goals.

## Data Limitations

Recorded hero appearances are incomplete. The database does not support reliable personalized gameplay analysis or opponent-specific counterpick recommendations. Stale data must be disclosed.

## Human Review and Security

The agent_writer role can read source data, record runs, and insert pending proposals. It cannot approve proposals or modify source data.

The app_reader role can update only the proposal review columns.

Both the chatbot and agent require sign-in.

## Permission Verification

Pending implementation and testing in Part B.
