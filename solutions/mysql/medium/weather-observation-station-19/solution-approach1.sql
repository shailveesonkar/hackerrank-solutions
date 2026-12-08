-- ──────────────────────────────────────────────────
-- Link        https://www.hackerrank.com/challenges/weather-observation-station-19/problem?isFullScreen=true
-- Problem     Weather Observation Station 19
-- Difficulty  Medium
-- Subdomain   Aggregation
-- Platform    HackerRank
-- Language    mysql
-- Status      Accepted
-- Submitted   2026-12-08, 09:58 a.m.
-- ──────────────────────────────────────────────────

/*
Enter your query here.
*/
SELECT 
ROUND(
    SQRT(
        POWER(
            MIN(LAT_N)- MAX(LAT_N)
            ,2) + 
            POWER(
                MIN(LONG_W) - MAX(LONG_W)
                ,2)
    )
    ,4)
FROM STATION;
