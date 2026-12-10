# Usage Log (Weeks 4&ndash;8)

Every time you use your own website for your real decision, add a row, using the same columns as
your baseline log plus two more. Time yourself again so you can compare with your baseline.

| Date | What I was deciding | What I used on the site (views / chatbot / agent) | Time (min) | Did it help? Why or why not? | What I wished I knew | Confidence (1&ndash;5) |
|---|---|---|---|---|---|---|
|  |  |  |  |  |  |  |

**Notes on anything that went wrong, or that I didn't trust:**
# Milestone 4 – Usage Log

**Student:** Tyler Tieman  
**Project:** Dota 2 Analytics Assistant  
**Date:** December 9, 2026

## Recorded Usage Tests

| Test | Task | Time | Confidence | AI Used |
|---|---|---|---|---|
| 1 | Identify heroes with high win rates | 60 seconds | 4/5 | No |
| 2 | Identify the most popular hero in higher-ranked matches | 60 seconds | 5/5 | No |

## Test 1 – Hero Selection

I used the Hero Win Rates dashboard to identify three potential heroes. Their win rates were either above or close to 60%. I completed the task in one minute and rated my confidence as 4 out of 5.

The individual hero names were not recorded during this test.

## Test 2 – Higher-Ranked Matches

I used the Higher-Ranked Matches dashboard to identify Sniper as the most frequently appearing hero. Sniper had more than 5,000 additional recorded appearances compared with the second-highest hero.

I completed the task in one minute and rated my confidence as 5 out of 5.

## Preliminary Performance Results

- Original workflow median: 10 minutes
- Dashboard average: 1 minute
- Estimated time saved per comparable decision: 9 minutes
- Observed time reduction: 90%
- Average confidence: 4.5 out of 5
- Number of completed dashboard tests: 2

These preliminary results suggest that the dashboard can reduce decision-making time without requiring generative AI. Additional usage tests are necessary to establish consistent performance.

## Proposed Improvement

Add a CSV download option to each dashboard view so users can save the exact hero names, win rates, appearance counts, and filtered results for future reference.

This improvement would also make evaluation and verification easier.

## Limitations

No specific user frustrations were recorded during these two tests. However, the existing stale-data warning remains an important limitation. High confidence in the dashboard results does not guarantee that the underlying statistics represent current gameplay conditions.
## Implemented Improvement and Verification

Based on the two timed usage tests, I added CSV download buttons to all three dashboard views.

The improvement allows users to save filtered results and retain the exact statistics used in their decisions.

### Verification Results

| Feature | Result |
|---|---|
| Download Win Rates CSV | PASS |
| Download Popularity CSV | PASS |
| Download Ranked Statistics CSV | PASS |
| Render deployment | PASS |

All three CSV files downloaded successfully from the public website.

**Implementation commit:** `74ae287`

**Testing date:** December 9, 2026

The improvement required no additional database permissions, paid services, or changes to the automatic synchronization process.

Download functionality was verified, but the CSV contents have not been independently compared against SQL results.
