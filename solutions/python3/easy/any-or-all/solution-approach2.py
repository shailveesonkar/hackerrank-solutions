# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/challenges/any-or-all/problem?isFullScreen=true
# Problem     Any or All
# Difficulty  Easy
# Subdomain   Built-Ins
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-16, 03:18 p.m.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
num = [int(input())]
l = list(map(int, input().split()))
print(all(i>0 for i in l) and any(str(i)==str(i)[::-1] for i in l))
