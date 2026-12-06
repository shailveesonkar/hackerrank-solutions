# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/challenges/collections-counter/problem?isFullScreen=true
# Problem     collections.Counter()
# Difficulty  Easy
# Subdomain   Collections
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-06, 11:40 a.m.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT

from collections import Counter

X = int(input())
shoes = Counter(map(int, input().split()))

N = int(input())
total = 0

for i in range(N):
    size, price = map(int, input().split())

    if shoes[size] > 0:
        total += price
        shoes[size] -= 1

print(total)
