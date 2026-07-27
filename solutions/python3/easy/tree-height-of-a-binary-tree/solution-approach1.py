# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/bca3g-27-07-26-hackathon4/challenges/tree-height-of-a-binary-tree/problem?isFullScreen=true
# Problem     Tree: Height of a Binary Tree
# Difficulty  Easy
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-07-27, 11:43 a.m.
# ──────────────────────────────────────────────────



# Enter your code here. Read input from STDIN. Print output to STDOUT
'''
class Node:
      def __init__(self,info): 
          self.info = info  
          self.left = None  
          self.right = None 
           

       // this is a node of the tree , which contains info as data, left , right
'''
def height(root):
    if root is None:
        return -1
        
    left_height = height(root.left)
    right_height = height(root.right)
    
    
    return max(left_height , right_height) +1

