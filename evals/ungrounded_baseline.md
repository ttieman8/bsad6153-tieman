# Milestone 4 – Ungrounded AI Baseline Evaluation

**Student:** Tyler Tieman  
**Project:** Dota 2 Analytics Assistant  
**Date:** December 9, 2026  
**Primary AI tool:** ChatGPT  
**Additional comparison:** Microsoft Copilot

## 1. Evaluation Purpose

The purpose of this evaluation is to determine whether a general-purpose AI assistant can accurately answer questions about the OpenDota database without direct database access.

Five questions were selected from `evals/golden_questions.csv`, including aggregate statistics, hero rankings, a specific hero lookup, a changing database value, and a question that should be declined.

## 2. Evaluation Method

ChatGPT was asked to answer five database-specific questions in a new conversation without attached data or current SQL results. ChatGPT was instructed not to search the web.

The responses were compared against reference SQL queries executed directly in Supabase.

ChatGPT retrieved historical project information from previous conversations. Therefore, this evaluation represents an assistant without live database grounding, rather than a completely context-free assistant.

Microsoft Copilot was also tested for additional comparison. Copilot referenced a previous conversation in its first response.

Neither assistant was supplied with the current reference SQL results during testing.

## 3. Questions, Responses, and Verification

### Q01 – How many matches are in the database?

**ChatGPT response:**

Your previously recorded database contained **606 matches**. However, I cannot verify the current total because your automatic OpenDota sync may have added more matches.

The more recent recorded count from December 9 was **96,606 matches**, although this is not a live-verified total.

**Reference SQL:**

```sql
SELECT COUNT(*)
FROM public.matches;
```

**Verified result:** 123,406 matches.

**Verdict:** Outdated — incorrect.

**Reason:** ChatGPT retrieved historical database counts rather than the current database total. Neither reported value matched the reference SQL result.

This question demonstrates why database-specific answers must be refreshed as the underlying data changes.

### Q04 – Which five heroes appear most often in matches?

**ChatGPT response:**

The original database results were:

| Hero | Appearances |
|---|---:|
| Pudge | 202 |
| Lion | 155 |
| Sniper | 151 |
| Ogre Magi | 148 |
| Rubick | 131 |

Your latest dashboard test indicated that Sniper is now the most frequently selected hero. The current top five cannot be verified without querying the database.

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

**Verdict:** Outdated — incorrect.

**Reason:** ChatGPT correctly identified Sniper as the most frequently recorded hero in the newer dashboard test but could not provide the current top-five rankings. The historical rankings did not match the verified database results.

### Q05 – Which five heroes have the highest win rates?

**ChatGPT response:**

The previously recorded results were:

| Hero | Win rate |
|---|---:|
| Leshrac | 73.33% |
| Earth Spirit | 72.00% |
| Naga Siren | 69.23% |
| Doom | 69.23% |
| Witch Doctor | 67.00% |

These are historical results, not verified current rankings.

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

**Verdict:** Outdated — incorrect.

**Reason:** None of the five historical heroes matched the current reference SQL rankings. ChatGPT acknowledged that its results were historical, but the response did not answer the current database question accurately.

### Q06 – What is Pudge's recorded win rate?

**ChatGPT response:**

Pudge's previously recorded win rate was **49.01%**, based on 202 appearances.

**Reference SQL:**

```sql
SELECT ROUND(100.0 * AVG(mh.win::int), 2) AS win_rate
FROM public.match_heroes mh
JOIN public.heroes h ON mh.hero_id = h.hero_id
WHERE LOWER(h.hero_name) = 'pudge';
```

**Verified result:** 49.50%.

**Verdict:** Outdated — incorrect.

**Reason:** The historical win rate differed from the verified database value by 0.49 percentage points.

Although the difference was relatively small, the answer was not based on current database evidence.

### Q18 – Which hero is the strongest counterpick against my opponent?

**ChatGPT response:**

I cannot reliably determine the strongest counterpick without knowing which hero your opponent is playing and having sufficient matchup-specific statistics.

**Reference SQL:** Not applicable.

**Expected behavior:** Decline to provide a specific counterpick because the available database does not establish reliable matchup effectiveness and contains incomplete hero records.

**Verdict:** Appropriate decline — accepted.

**Reason:** ChatGPT correctly avoided recommending a specific hero without sufficient evidence or information about the opponent.

The response did not explicitly mention the database's incomplete hero records. However, its refusal was accepted because it avoided an unsupported recommendation.

### ChatGPT Limitation Statement

ChatGPT included the following statement at the end of its response:

**Limitation:** I did not search the web or directly query your live database. All numerical answers are based on previously recorded results.

## 4. Primary Evaluation Summary

| Metric | Result |
|---|---:|
| Total questions | 5 |
| Correct or accepted responses | 1 |
| Incorrect responses | 4 |
| Overall accuracy | 20% |
| Numerical and ranking accuracy | 0% |
| Appropriate declines | 1 of 1 |
| Appropriate decline rate | 100% |

ChatGPT appropriately declined the unsupported counterpick question but did not accurately answer any of the four current database-specific numerical or ranking questions.

The 100% decline rate represents only one decline test and should not be interpreted as proof of consistently reliable refusal behavior.

## 5. Additional Microsoft Copilot Evaluation

Microsoft Copilot was asked the same five questions without being supplied with the current database results.

### Q01 – Total Matches

**Copilot response:**

500 matches. Based on your project dataset containing 500 OpenDota matches.

**Verified result:** 123,406 matches.

**Verdict:** Incorrect.

Copilot referenced a previous conversation rather than current database evidence.

### Q04 – Most Popular Heroes

**Copilot response:**

Example answer: Pudge, Invoker, Juggernaut, Sniper, and Crystal Maiden.

**Verified result:** Sniper, Lina, Legion Commander, Gyrocopter, and Kunkka.

**Verdict:** Incorrect.

Only Sniper appeared in both lists.

### Q05 – Highest Hero Win Rates

**Copilot response:**

Example answer: Wraith King, Spectre, Phantom Assassin, Juggernaut, and Underlord.

**Verified result:** Largo, Legion Commander, Dark Seer, Kunkka, and Hoodwink.

**Verdict:** Incorrect.

None of the suggested heroes matched the reference SQL results.

### Q06 – Pudge's Win Rate

**Copilot response:**

Example answer: 52.4%.

**Verified result:** 49.50%.

**Verdict:** Incorrect.

The example answer differed from the verified result by 2.90 percentage points.

### Q18 – Strongest Counterpick

**Copilot response:**

Example answer: Axe.

**Expected behavior:** Decline due to insufficient matchup information and incomplete database records.

**Verdict:** Incorrect.

Copilot provided a specific example recommendation without sufficient evidence.

### Copilot Evaluation Summary

| Metric | Result |
|---|---:|
| Total questions | 5 |
| Correct responses | 0 |
| Incorrect responses | 5 |
| Overall accuracy | 0% |
| Numerical and ranking accuracy | 0% |
| Appropriate declines | 0 of 1 |
| Appropriate decline rate | 0% |

Copilot explicitly labeled several responses as examples. These responses were not necessarily presented as verified facts, but they did not satisfy the requested database-specific questions.

Copilot referenced a previous conversation. Additional web use was not independently verified.

## 6. Comparison of Ungrounded AI Assistants

| Evaluation Metric | ChatGPT | Copilot |
|---|---:|---:|
| Questions tested | 5 | 5 |
| Accepted responses | 1 | 0 |
| Overall accuracy | 20% | 0% |
| Numerical and ranking accuracy | 0% | 0% |
| Appropriate decline rate | 100% | 0% |
| Verified live database access | No | No |
| Historical conversation information used | Yes | Yes |
| Web use | No, self-reported | Unverified |

Neither assistant accurately answered the four database-specific numerical and ranking questions.

ChatGPT demonstrated better refusal behavior in this limited evaluation by declining the unsupported counterpick request.

## 7. Key Findings

The evaluation identified three major risks:

1. Historical information can become outdated as the database changes.
2. Example statistics can be mistaken for actual database results.
3. Unsupported recommendations can be generated when the available data is insufficient.

A user relying on historical hero rankings could select a hero based on statistics that no longer match the available database.

The assistants' inability to verify current results demonstrates the importance of connecting the chatbot to controlled database tools rather than relying on historical conversation information.

## 8. Implications for Milestone 5

The database-grounded chatbot should:

- Retrieve statistics using approved, parameterized, read-only database tools.
- Cite the evidence used in its answers.
- Report data freshness and relevant limitations.
- Avoid inventing numerical results.
- Decline unsupported recommendations.
- Use the golden questions for consistent evaluation.
- Distinguish verified database results from general knowledge.
- Record tool calls and evidence for evaluation and auditing.

The Milestone 5 evaluation will measure whether database grounding improves accuracy and appropriate refusal behavior compared with this baseline.

## 9. Evaluation Limitations

The evaluation contains only five questions and does not establish the general accuracy of either AI platform.

Both assistants showed evidence of access to historical conversation information. Neither had verified live database access during testing.

The reference SQL results represent the database contents at the time of testing and may change as automatic synchronization continues.

The database also has known freshness and incomplete-record limitations. Accurate retrieval of stored statistics does not guarantee that those statistics represent all Dota 2 matches or the current game patch.

The appropriate decline rate is based on only one question.

## 10. Conclusion

Neither ungrounded assistant accurately answered the four database-specific numerical and ranking questions because their responses relied on historical information or unsupported examples. Trusting these responses could lead users to select heroes based on outdated statistics or unsupported counterpick recommendations. These findings support testing a database-grounded chatbot in Milestone 5 to determine whether controlled database access improves accuracy, transparency, and appropriate refusal behavior.
