# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/challenges/recursive-digit-sum/problem?isFullScreen=true
# Problem     Recursive Digit Sum
# Difficulty  Medium
# Subdomain   Recursion
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-07-15, 10:20 a.m.
# ──────────────────────────────────────────────────

#!/bin/python3

import math
import os
import random
import re
import sys

#
# Complete the 'superDigit' function below.
#
# The function is expected to return an INTEGER.
# The function accepts following parameters:
#  1. STRING n
#  2. INTEGER k
#

def superDigit(n, k):
    s= sum(int(c) for c in n)
    if s==0:
        return 0
    total = (s%9) * (k%9)
    total = total % 9
    if total == 0:
        return 9
    
    return total
        
    
    
      
    
    
    
    

if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')

    first_multiple_input = input().rstrip().split()

    n = first_multiple_input[0]

    k = int(first_multiple_input[1])

    result = superDigit(n, k)

    fptr.write(str(result) + '\n')

    fptr.close()
