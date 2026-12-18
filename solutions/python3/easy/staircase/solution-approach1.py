# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/challenges/staircase/problem?isFullScreen=true
# Problem     Staircase
# Difficulty  Easy
# Subdomain   Warmup
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-18, 11:00 a.m.
# ──────────────────────────────────────────────────

#!/bin/python3

import math
import os
import random
import re
import sys

#
# Complete the 'staircase' function below.
#
# The function accepts INTEGER n as parameter.
#

def staircase(n):
    # Write your code here
    i = 1
    while i<=n:
        j = 1
        while j<=n:
            if j>=1 and j>=(n+1)-i:
                print("#", end = "")
            else:
                print(" ", end = "")
            j+=1
        print()
        i+=1
            
if __name__ == '__main__':
    n = int(input().strip())

    staircase(n)
