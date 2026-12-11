# Part C — User Test

## Test Information
- Test partner: Justin Haug
- Date: December 10, 2026
- Testing method: Remote website testing using the provided website and task instructions.
- Website: https://dota2-analytics-tieman-m5.onrender.com/

## Task 1 — Data View
- Completed: yes
- Time taken: a few seconds
- Confusion or errors: no confusion or errors
- User trust and reasoning: Yes. There's enough historical data. 

## Task 2 — Chatbot
- Completed: yes
- Time taken: a few seconds
- Confusion or errors: First question performed well. The second question gave a warning (I cannot identify a reliable counterpick. The database lacks reliable opponent matchup evidence)
- Out-of-bounds request correctly declined: yes
- User trust and reasoning:  Yes. I believe the site stays within its parameters. 

## Task 3 — Agent and Proposal
- Completed: no 
- Time taken: a few seconds
- Error encountered: It is giving me "The agent could not complete the request."
- Proposal accepted or rejected: Three heroes based on historical win rates. Largo, Marci, Sniper. For some reason, the agent couldn't complete my request. I do see previous pending results but didn't want to accept OR reject since I didn't initiate them. 

- User trust and reasoning: Yes, the system is fine. It just ran into a bug. 

## Closing Questions

### Would you use this system?
Answer: yes, this is a very cool system.

### What would stop you?
Answer: norhing, the system is good and intriguing.

### What would you never let it do?
Answer: Add a villain (joking).

## Overall Findings

- Tasks completed: 2 out of 3
- Completion rate: 66.7%
- Main strength: The dashboard was easy to navigate, and the chatbot successfully answered a normal statistical question and declined an unsupported counterpick request.
- Main issue: The recommendation agent failed to complete the requested task. It returned an error before generating a new proposal.
- Recommended improvement: Improve agent reliability, investigate the API error, and ensure that users can successfully generate and review new proposals.

### Additional Observations

The tester completed the dashboard and chatbot tasks within a few seconds and reported no confusion. The tester expressed interest in using the system and considered it a unique and interesting idea.

The agent task was unsuccessful. The tester appropriately avoided accepting or rejecting previous proposals that they had not initiated.

Overall, the test showed that the dashboard and chatbot were easier to use reliably than the recommendation agent. Further testing is needed to improve the agent before broader adoption.
