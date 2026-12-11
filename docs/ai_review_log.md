# AI Draft Review Log

**Student:** Tyler Tieman  
**Project:** Dota 2 Analytics Assistant  
**Date:** December 11, 2026

I used AI to organize and draft the Final Business Case. I reviewed the draft against my evaluation report, implementation brief, usage log, agent traces, red-team results, permissions matrix, and independent user test.

## Corrections Made During the Audit

| AI draft issue or potential overstatement | Correction made |
|---|---|
| Treating the targeted chatbot retest as full-system accuracy | Clarified that 100% applied only to six targeted questions, not all 22 golden questions. |
| Treating reconstructed baseline times as live measurements | Identified the five original baseline entries as reconstructed. |
| Claiming consistent 90% time savings | Described the result as preliminary and based on two timed dashboard tests. |
| Attributing dashboard savings to AI | Clarified that both timed tests used the dashboard without AI. |
| Treating agent evaluation success as proof of reliability | Included Justin's independent agent failure. |
| Treating estimated token costs as actual provider charges | Distinguished estimated paid-equivalent costs from recorded $0 API charges. |
| Claiming complete synchronization | Disclosed the approximately 162-hour data freshness problem and incomplete historical catch-up. |
| Claiming complete security | Clarified that eight successful red-team tests do not guarantee complete security. |
| Treating the agent's estimated cost limit as a hard financial cap | Explained that it is not a provider-enforced spending limit. |
| Claiming a reliable monthly personal usage rate | Explained that the exact number of personal chatbot and agent uses was not recorded. |
| Treating the classmate test as fully successful | Reported two of three tasks completed and the 66.7% completion rate. |

## Final Audit

I retained the distinction between measured results, estimates, reconstructed baseline entries, and proposed monitoring thresholds.

I also checked that the final recommendation follows the evidence: retain the dashboard, continue the controlled chatbot pilot, and improve agent reliability before wider adoption.

The report does not claim that the system guarantees wins, provides reliable opponent-specific counterpicks, or is ready for unrestricted deployment.
