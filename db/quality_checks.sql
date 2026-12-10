-- Milestone 3: Data Quality Checks
-- Dota 2 Analytics Assistant
-- Tyler Tieman

-- 1. Table row counts
SELECT 'players' AS table_name, COUNT(*) AS row_count
FROM public.players
UNION ALL
SELECT 'heroes', COUNT(*) FROM public.heroes
UNION ALL
SELECT 'matches', COUNT(*) FROM public.matches
UNION ALL
SELECT 'match_heroes', COUNT(*) FROM public.match_heroes
UNION ALL
SELECT 'sync_runs', COUNT(*) FROM public.sync_runs;

-- 2. Missing and invalid values
SELECT
    COUNT(*) AS total_matches,
    COUNT(*) FILTER (WHERE avg_rank_tier IS NULL) AS missing_rank,
    COUNT(*) FILTER (WHERE start_time IS NULL) AS missing_start,
    COUNT(*) FILTER (WHERE duration IS NULL) AS missing_duration,
    COUNT(*) FILTER (WHERE radiant_win IS NULL) AS missing_winner,
    COUNT(*) FILTER (WHERE duration = 0) AS zero_duration,
    COUNT(*) FILTER (WHERE duration < 0) AS negative_duration,
    COUNT(*) FILTER (
        WHERE avg_rank_tier NOT BETWEEN 1 AND 80
    ) AS invalid_ranks
FROM public.matches;

-- 3. Duplicate matches
SELECT
    COUNT(*) AS total_matches,
    COUNT(DISTINCT match_id) AS unique_matches,
    COUNT(*) - COUNT(DISTINCT match_id) AS duplicates
FROM public.matches;

-- 4. Duplicate hero appearances
SELECT match_id, hero_id, COUNT(*) AS occurrences
FROM public.match_heroes
GROUP BY match_id, hero_id
HAVING COUNT(*) > 1;

-- 5. Hero data completeness
WITH hero_counts AS (
    SELECT m.match_id, COUNT(mh.hero_id) AS hero_count
    FROM public.matches m
    LEFT JOIN public.match_heroes mh
        ON m.match_id = mh.match_id
    GROUP BY m.match_id
)
SELECT
    COUNT(*) AS total_matches,
    COUNT(*) FILTER (WHERE hero_count = 10) AS complete,
    COUNT(*) FILTER (WHERE hero_count < 10) AS incomplete,
    COUNT(*) FILTER (WHERE hero_count > 10) AS excessive,
    COUNT(*) FILTER (WHERE hero_count = 0) AS no_heroes
FROM hero_counts;

-- 6. Orphaned match references
SELECT COUNT(*) AS orphaned_matches
FROM public.match_heroes mh
LEFT JOIN public.matches m
    ON mh.match_id = m.match_id
WHERE m.match_id IS NULL;

-- 7. Orphaned hero references
SELECT COUNT(*) AS orphaned_heroes
FROM public.match_heroes mh
LEFT JOIN public.heroes h
    ON mh.hero_id = h.hero_id
WHERE h.hero_id IS NULL;

-- 8. Historical coverage by UTC date
SELECT
    (start_time AT TIME ZONE 'UTC')::date AS match_date,
    COUNT(*) AS matches
FROM public.matches
GROUP BY 1
ORDER BY 1;

-- 9. Fairness and rank representation
WITH rank_groups AS (
    SELECT CASE
        WHEN avg_rank_tier BETWEEN 10 AND 19 THEN 'Herald'
        WHEN avg_rank_tier BETWEEN 20 AND 29 THEN 'Guardian'
        WHEN avg_rank_tier BETWEEN 30 AND 39 THEN 'Crusader'
        WHEN avg_rank_tier BETWEEN 40 AND 49 THEN 'Archon'
        WHEN avg_rank_tier BETWEEN 50 AND 59 THEN 'Legend'
        WHEN avg_rank_tier BETWEEN 60 AND 69 THEN 'Ancient'
        WHEN avg_rank_tier BETWEEN 70 AND 79 THEN 'Divine'
        WHEN avg_rank_tier = 80 THEN 'Immortal'
        ELSE 'Unknown'
    END AS rank_group
    FROM public.matches
)
SELECT
    rank_group,
    COUNT(*) AS matches,
    ROUND(100.0 * COUNT(*) / SUM(COUNT(*)) OVER (), 2)
        AS percentage
FROM rank_groups
GROUP BY rank_group
ORDER BY matches DESC;

-- 10. Synchronization history
SELECT
    started_at,
    finished_at,
    status,
    records_fetched,
    records_inserted,
    records_updated,
    trigger
FROM public.sync_runs
ORDER BY started_at DESC;
