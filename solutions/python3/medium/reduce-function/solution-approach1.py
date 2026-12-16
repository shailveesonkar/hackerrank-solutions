# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/challenges/reduce-function/problem?isFullScreen=true
# Problem     Reduce Function
# Difficulty  Medium
# Subdomain   Python Functionals
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-16, 02:47 p.m.
# ──────────────────────────────────────────────────


def product(fracs):
    t = reduce(lambda x, y: x * y, fracs)
    return t.numerator, t.denominator


#hacker rank gives input and below code 
    # fracs = []
    # for _ in range(int(input())):
    #     fracs.append(Fraction(*map(int, input().split())))
    # result = product(fracs)
    # print(*result)
