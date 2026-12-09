# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/challenges/np-polynomials/problem?isFullScreen=true
# Problem     Polynomials
# Difficulty  Easy
# Subdomain   Numpy
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-09, 10:12 p.m.
# ──────────────────────────────────────────────────

import numpy




P = list(map(float, input().split()))
x = float(input())

print(numpy.polyval(P, x))
