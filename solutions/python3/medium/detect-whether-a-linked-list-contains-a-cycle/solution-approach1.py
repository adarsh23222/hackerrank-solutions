# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/bca3g-27-07-26-hackathon4/challenges/detect-whether-a-linked-list-contains-a-cycle/problem?isFullScreen=true
# Problem     Cycle Detection
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-07-27, 11:52 a.m.
# ──────────────────────────────────────────────────



# Complete the has_cycle function below.

#
# For your reference:
#
# SinglyLinkedListNode:
#     int data
#     SinglyLinkedListNode next
#
#
def has_cycle(head):
    slow = fast = head
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
        
        if slow == fast:
            return 1
    return 0        

