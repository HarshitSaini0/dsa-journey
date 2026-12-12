"""
Problem: 21. merge-two-sorted-lists
Link: https://leetcode.com/problems/merge-two-sorted-lists/
Pattern: linked-list
Difficulty: Easy
Date: 2026-12-11

--- PROBLEM DESCRIPTION ---
Merge two sorted linked lists into one sorted list by splicing together the nodes of the first two lists. Constraints: lists are sorted, length is between 0 and 50.

--- THOUGHT PROCESS ---
1. The Trap (Initial brute-force / wrong intuition / edge case missed):
   Forgetting to handle cases where one list is empty or failing to attach the remaining tail of the non-exhausted list.

2. The Trigger (What constraint or keyword pointed to the optimal approach?):
   The sorted property of the input lists allows for a linear merge process by comparing head nodes iteratively.

3. Complexity:
   - Time: O(n + m) -> We traverse each node of both linked lists exactly once where n and m are the lengths.
   - Space: O(1) -> We only use a constant amount of extra space for pointers regardless of the input size.

4. What Else? (Alternative approaches or trade-offs):
   A recursive approach is also possible, though it incurs O(n + m) space complexity due to the call stack.
"""

# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def mergeTwoLists(self, list1: ListNode | None, list2: ListNode | None) -> ListNode | None:
        dummy = ListNode()
        curr = dummy

        while list1 and list2:A
            if list1.val < list2.val:
                curr.next = list1
                list1 = list1.next
            else:
                curr.next = list2
                list2 = list2.next
            curr = curr.next

        # Attach whichever list still has remaining nodes
        curr.next = list1 if list1 else list2

        return dummy.next
