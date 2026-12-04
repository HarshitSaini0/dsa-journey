"""
Problem: 2810. first-matching-character-from-both-ends
Link: https://leetcode.com/problems/first-matching-character-from-both-ends/
Pattern: two-pointers
Difficulty: Medium
Date: 2026-12-04

--- PROBLEM DESCRIPTION ---
Given a string, find the smallest index i such that the character at index i matches the character at index n-1-i.

--- THOUGHT PROCESS ---
1. The Trap (Initial brute-force / wrong intuition / edge case missed):
   The loop range must correctly cover the middle element for odd-length strings to avoid missing the center match.

2. The Trigger (What constraint or keyword pointed to the optimal approach?):
   The problem asks for a comparison between symmetric positions from both ends of the string.

3. Complexity:
   - Time: O(n) -> The algorithm iterates through at most half of the string length once.
   - Space: O(1) -> Only a constant amount of extra space is used regardless of input size.

4. What Else? (Alternative approaches or trade-offs):
   This can also be solved using two pointers starting at 0 and n-1, moving inward until a match is found.
"""

class Solution(object):
    def firstMatchingIndex(self, s):
        n = len(s)
        for i in range((n//2 )+ 1):
            if s[i]==s[n-i-1]:
                return i
            
        return -1
