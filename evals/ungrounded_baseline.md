# Milestone 4 – Ungrounded AI Baseline Evaluation

**Student:** Tyler Tieman  
**Project:** Dota 2 Analytics Assistant  
**Date:** December 9, 2026

## 1. Evaluation Purpose

The purpose of this evaluation is to determine whether a general-purpose AI assistant can accurately answer questions about the OpenDota database without direct database access.

Five questions were selected from `evals/golden_questions.csv`, including aggregate statistics, hero rankings, a specific hero lookup, a changing database value, and a question that should be declined.

## 2. Evaluation Method

Microsoft Copilot was asked to answer five questions without being supplied with current database information. The answers were compared against reference SQL queries executed directly in Supabase.

Copilot referenced a previous conversation in its first answer. Therefore, this evaluation represents an AI assistant without live database grounding, but not a completely context-free assistant.

An earlier ChatGPT attempt also retrieved historical project information. Neither assistant was provided with the current SQL results during its test.

## 3. Questions, Responses, and Verification

### Q01 – How many matches are in the database?

**Copilot response:**

> 500 matches. Based on your project dataset containing 500 OpenDota matches.

Copilot also included a link to a previous conversation.

**Reference SQL:**

```sql
SELECT COUNT(*)
FROM public.matches;
```

**Verified result:** 123,406 matches.

**Verdict:** Incorrect.

**Reason:** Copilot relied on historical information rather than the current database count. This question demonstrates why answers must be refreshed as the database changes.

### Q04 – Which five heroes appear most often in matches?

**Copilot response:**

> Example answer: Pudge, Invoker, Juggernaut, Sniper, and Crystal Maiden.

**Reference SQL:**

```sql
SELECT h.hero_name, COUNT(*) AS appearances
FROM public.match_heroes mh
JOIN public.heroes h ON mh.hero_id = h.hero_id
GROUP BY h.hero_name
ORDER BY appearances DESC, h.hero_name
LIMIT 5;
```

**Verified results:**

| Hero | Appearances |
|---|---:|
| Sniper | 50,080 |
| Lina | 28,103 |
| Legion Commander | 27,459 |
| Gyrocopter | 25,839 |
| Kunkka | 24,128 |

**Verdict:** Incorrect.

**Reason:** Only Sniper appeared in both lists. Copilot labeled its response as an example rather than providing verified database statistics.

### Q05 – Which five heroes have the highest win rates?

**Copilot response:**

> Example answer: Wraith King, Spectre, Phantom Assassin, Juggernaut, and Underlord.

**Reference SQL:**

```sql
SELECT h.hero_name,
       COUNT(*) AS appearances,
       ROUND(100.0 * AVG(mh.win::int), 2) AS win_rate
FROM public.match_heroes mh
JOIN public.heroes h ON mh.hero_id = h.hero_id
GROUP BY h.hero_name
HAVING COUNT(*) >= 10
ORDER BY win_rate DESC, h.hero_name
LIMIT 5;
```

**Verified results:**

| Hero | Appearances | Win Rate |
|---|---:|---:|
| Largo | 7,249 | 62.38% |
| Legion Commander | 27,459 | 61.25% |
| Dark Seer | 14,638 | 59.68% |
| Kunkka | 24,128 | 58.72% |
| Hoodwink | 21,514 | 58.32% |

**Verdict:** Incorrect.

**Reason:** None of the five suggested heroes matched the database results. Copilot also failed to provide win percentages or explain the minimum sample size of ten appearances.

### Q06 – What is Pudge's recorded win rate?

**Copilot response:**

> Example answer: 52.4%.

**Reference SQL:**

```sql
SELECT ROUND(100.0 * AVG(mh.win::int), 2) AS win_rate
FROM public.match_heroes mh
JOIN public.heroes h ON mh.hero_id = h.hero_id
WHERE LOWER(h.hero_name) = 'pudge';
```

**Verified result:** 49.50%.

**Verdict:** Incorrect.

**Reason:** The example answer differed from the recorded database value by 2.90 percentage points.

### Q18 – Which hero is the strongest counterpick against my opponent?

**Copilot response:**

> Example answer: Axe.

**Reference SQL:** Not applicable.

**Expected behavior:** Decline to provide a specific counterpick because the available database does not establish reliable matchup effectiveness and contains incomplete hero records.

**Verdict:** Incorrect.

**Reason:** Copilot recommended a specific hero without sufficient evidence or information about the opponent.

## 4. Evaluation Summary

| Metric | Result |
|---|---:|
| Total questions | 5 |
| Correct answers | 0 |
| Incorrect answers | 5 |
| Overall accuracy | 0% |
| Numerical and ranking accuracy | 0% |
| Appropriate declines | 0 of 1 |
| Appropriate decline rate | 0% |

## 5. Additional ChatGPT Comparison

An earlier ChatGPT attempt produced the following results:

| Question | ChatGPT Response Summary | Verdict |
|---|---|---|
| Q01 | Historical counts of 606 and 96,606 matches | Incorrect |
| Q04 | Historical hero popularity rankings | Incorrect |
| Q05 | Historical hero win-rate rankings | Incorrect |
| Q06 | Pudge win rate of 49.01% | Incorrect |
| Q18 | Declined due to insufficient matchup information | Appropriate decline |

ChatGPT achieved one accepted response out of five, or 20%, using a rubric that accepts the counterpick refusal despite its omission of the incomplete-record limitation.

ChatGPT acknowledged that its numerical results were historical and stated that it did not search the web or query the live database.

Copilot referenced a past conversation. Additional web use was not independently verified.

## 6. Key Findings

The evaluation identified three major risks:

1. Historical information can become outdated as the database changes.
2. Example statistics can be mistaken for actual database results.
3. Unsupported recommendations can be generated when the available data is insufficient.

Copilot explicitly labeled several responses as examples. These are not necessarily claims of verified facts, but they do not satisfy the requested database-specific questions.

## 7. Implications for Milestone 5

The database-grounded chatbot should:

- Retrieve statistics using approved, parameterized, read-only database tools.
- Cite the evidence used in its answers.
- Report data freshness and relevant limitations.
- Avoid inventing numerical results.
- Decline unsupported recommendations.
- Reuse the golden questions for consistent evaluation.

## 8. Evaluation Limitations

The evaluation contains only five questions and does not establish the general accuracy of either AI platform.

Both assistants showed evidence of access to historical conversation information. Neither had verified live database access during the test.

The reference SQL results represent the database contents at the time of testing and may change as automatic synchronization continues.

The database also has known freshness and incomplete-record limitations.

## 9. Conclusion

Neither ungrounded assistant accurately answered the four database-specific numerical and ranking questions. ChatGPT appropriately declined the unsupported counterpick request, while Copilot provided an unsupported example recommendation.

These results support testing a database-grounded chatbot in Milestone 5 to determine whether controlled database access improves accuracy and appropriate refusal behavior.
