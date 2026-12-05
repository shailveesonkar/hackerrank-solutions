-- ──────────────────────────────────────────────────
-- Link        https://www.hackerrank.com/challenges/population-density-difference/problem?isFullScreen=true
-- Problem     Population Density Difference
-- Difficulty  Easy
-- Subdomain   Aggregation
-- Platform    HackerRank
-- Language    mysql
-- Status      Accepted
-- Submitted   2026-12-05, 10:29 a.m.
-- ──────────────────────────────────────────────────

SELECT (MAX(POPULATION))-(MIN(POPULATION))  FROM CITY ;
