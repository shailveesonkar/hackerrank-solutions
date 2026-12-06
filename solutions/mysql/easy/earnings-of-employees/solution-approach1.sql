-- ──────────────────────────────────────────────────
-- Link        https://www.hackerrank.com/challenges/earnings-of-employees/problem?isFullScreen=true
-- Problem     Top Earners
-- Difficulty  Easy
-- Subdomain   Aggregation
-- Platform    HackerRank
-- Language    mysql
-- Status      Accepted
-- Submitted   2026-12-06, 09:30 a.m.
-- ──────────────────────────────────────────────────

/*
Enter your query here.
*/

SELECT MAX(MONTHS * SALARY), 
       COUNT(*)
FROM EMPLOYEE
WHERE MONTHS * SALARY = (
    SELECT MAX(MONTHS * SALARY)
    FROM EMPLOYEE
)
;
