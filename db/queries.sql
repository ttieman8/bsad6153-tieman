-- Question 1: Which heroes have the highest win rates?

SELECT
    h.hero_name,
    COUNT(*) AS appearances,
    ROUND(100.0 * AVG(CASE WHEN mh.win THEN 1 ELSE 0 END), 2) AS win_rate
FROM heroes h
JOIN match_heroes mh
    ON h.hero_id = mh.hero_id
WHERE mh.win IS NOT NULL
GROUP BY h.hero_name
HAVING COUNT(*) >= 10
ORDER BY win_rate DESC, h.hero_name
LIMIT 10;


-- Question 2: Which heroes appear most often in matches?

SELECT
    h.hero_name,
    COUNT(*) AS appearances
FROM heroes h
JOIN match_heroes mh
    ON h.hero_id = mh.hero_id
GROUP BY h.hero_name
ORDER BY appearances DESC;


-- Question 3: Which heroes are most common in higher-ranked matches?

SELECT
    h.hero_name,
    COUNT(*) AS appearances,
    ROUND(AVG(m.avg_rank_tier), 2) AS average_rank
FROM heroes h
JOIN match_heroes mh
    ON h.hero_id = mh.hero_id
JOIN matches m
    ON mh.match_id = m.match_id
WHERE m.avg_rank_tier >= 50
GROUP BY h.hero_name
ORDER BY appearances DESC;


-- Question 4: Which heroes appeared most often in the last 90 days?

SELECT
    h.hero_name,
    COUNT(*) AS recent_matches
FROM heroes h
JOIN match_heroes mh
    ON h.hero_id = mh.hero_id
JOIN matches m
    ON mh.match_id = m.match_id
WHERE m.start_time >= NOW() - INTERVAL '90 days'
GROUP BY h.hero_name
ORDER BY recent_matches DESC;


-- Question 5: Do the most popular heroes also have high win rates?

-- Surprising result: Pudge was the most popular hero
-- with 202 appearances but only a 49.01% win rate.
-- Lion and Sniper also had win rates below 50%.
-- I expected popular heroes to win more often, but
-- the results suggest popularity does not necessarily
-- translate into better performance.

SELECT
    h.hero_name,
    COUNT(*) AS appearances,
    ROUND(100.0 * AVG(CASE WHEN mh.win THEN 1 ELSE 0 END), 2) AS win_rate
FROM heroes h
JOIN match_heroes mh
    ON h.hero_id = mh.hero_id
WHERE mh.win IS NOT NULL
GROUP BY h.hero_name
ORDER BY appearances DESC
LIMIT 10;
