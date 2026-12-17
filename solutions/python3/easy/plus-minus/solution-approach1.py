# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/challenges/plus-minus/problem?isFullScreen=true
# Problem     Plus Minus
# Difficulty  Easy
# Subdomain   Warmup
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-17, 10:03 p.m.
# ──────────────────────────────────────────────────

#!/bin/python3

import math
import os
import random
import re
import sys

#
# Complete the 'plusMinus' function below.
#
# The function accepts INTEGER_ARRAY arr as parameter.
#

def plusMinus(arr):
    n = len(arr)
    count_n = 0
    count_p = 0
    count_z = 0
    
    for i in arr :
        if i<0 :
            count_n +=1 
        elif i==0 :
            count_z +=1
        else :
            count_p +=1
    print(f"{count_p/n:.6f}")
    print(f"{count_n/n:.6f}")
    print(f"{count_z/n:.6f}")
    
if __name__ == '__main__':
    n = int(input().strip())

    arr = list(map(int, input().rstrip().split()))

    plusMinus(arr)
