# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/challenges/tree-level-order-traversal/problem?isFullScreen=true
# Problem     Tree: Level Order Traversal
# Difficulty  Easy
# Subdomain   Trees
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-07-22, 10:54 a.m.
# ──────────────────────────────────────────────────




"""
Node is defined as
self.left (the left child of the node)
self.right (the right child of the node)
self.info (the value of the node)
"""
def levelOrder(root):
    #Write your code here
    from collections import deque
    if not root :
        return 
    q = deque()
    q.append(root)
    
    while q :
        
        curr = q.popleft()  
        print(curr.info, end=' ')
        
        if curr.left:
            q.append(curr.left)
        if curr.right:
            q.append(curr.right)
    
        

