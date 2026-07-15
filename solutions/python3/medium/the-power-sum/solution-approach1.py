# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/challenges/the-power-sum/problem?isFullScreen=true
# Problem     The Power Sum
# Difficulty  Medium
# Subdomain   Recursion
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-07-15, 10:54 a.m.
# ──────────────────────────────────────────────────

#!/bin/python3

import math
import os
import random
import re
import sys

#
# Complete the 'powerSum' function below.
#
# The function is expected to return an INTEGER.
# The function accepts following parameters:
#  1. INTEGER X
#  2. INTEGER N
#

def powerSum(X, N):
    powers = []
    num = 1

    while num ** N <= X:
        powers.append(num ** N)
        num += 1

    
    dp = [0] * (X + 1)
    dp[0] = 1

    for power in powers:
        
        for s in range(X, power - 1, -1):
            dp[s] += dp[s - power]

    return dp[X]   
if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')

    X = int(input().strip())

    N = int(input().strip())

    result = powerSum(X, N)

    fptr.write(str(result) + '\n')

    fptr.close()
