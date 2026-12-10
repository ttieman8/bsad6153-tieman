# Milestone 4 – Peer Review

**Student:** Tyler Tieman  
**Project:** Dota 2 Analytics Assistant  
**Date:** December 9, 2026

## 1. Peer Review Assignment

- Student reviewed: Udara Fernando
- Assigned reviewer of my project: Justin Haug
- Project reviewed: Sleeper NFL Analytics & Grounded Assistant

**Pull request reviewed:**  
https://github.com/udara872fernando-tech/bsad6153-Fernando/pull/6

**Deployed website:**  
https://bsad6153-project-hqzn.onrender.com/

## 2. Website Testing

I opened the deployed website and reviewed its public interface.

| Test | Result |
|---|---|
| Website loads successfully | Pass |
| HTTPS connection | Pass |
| Data freshness timestamp | Pass |
| Assistant sign-in form | Visible |
| Public analytical charts | Not visible |
| Interactive dashboard filters | Not visible |

The password-protected assistant was not tested.

## 3. Peer Review Findings

### Finding 1 – Public Dashboard Accessibility

**Source:** Student-identified observation.

When I opened the website, I noticed that analytical data was not displayed publicly. The freshness banner and assistant sign-in form were visible, but no public charts or interactive data tables appeared.

**Recommendation:** Add or restore public analytical views that visitors can access without signing in.

### Finding 2 – Data Freshness

**Source:** AI-assisted, student-verified observation.

The website displayed a green freshness banner indicating that the last update occurred seven hours earlier, despite the reported six-hour synchronization schedule.

**Recommendation:** Consider a freshness threshold that more closely matches the synchronization schedule, including a reasonable grace period.

This observation does not establish that a scheduled synchronization failed.

### Finding 3 – Player Identification and Data Quality

**Source:** AI-assisted review of the student's documented data-quality findings.

The student's usage log identified unassigned players and duplicate normalized player-name and position groups.

**Recommendation:** Display player IDs, team assignments, and positions alongside player names to reduce ambiguity.

This is a proposed improvement rather than a confirmed defect in the deployed assistant.

## 4. Positive Feedback

The website loaded successfully, provided a clear project description, displayed a data freshness timestamp, and presented a password-protected assistant sign-in form.

## 5. AI Assistance and Student Verification

ChatGPT assisted with identifying review topics and organizing the feedback.

I personally opened the deployed website, observed the missing public analytical views, confirmed the displayed freshness timestamp, and submitted the peer review through GitHub.

The review distinguishes confirmed observations from recommendations that require further testing.

## 6. Outgoing Peer Review Status

Completed on December 9, 2026.

Three substantive findings were submitted through GitHub pull request #6.

## 7. Incoming Peer Review Status

**Reviewer:** Justin Haug

**Status:** Pending.

Feedback received, responses, and resulting application changes will be documented here once the assigned reviewer completes the review.
