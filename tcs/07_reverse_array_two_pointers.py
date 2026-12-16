# ============================================================
# PROBLEM 07: REVERSE ARRAY
# Pattern: Two Pointers — Opposite Direction
# ============================================================
#
# Problem:
# Reverse the elements of an array in-place.
#
# Example:
# Input:  [1, 2, 3, 4, 5]
# Output: [5, 4, 3, 2, 1]
#
# APPROACH:
# 1. Set i = 0 (first index).
# 2. Set j = len(arr) - 1 (last index).
# 3. While i < j, swap arr[i] and arr[j].
# 4. Move i forward and j backward.
# 5. Stop when the pointers meet or cross.
#
# WHY IT WORKS:
# Each swap places two elements in their correct reversed
# positions. The pointers then move inward to the next pair.
# A middle element in an odd-length array stays in place.
#
# ============================================================
# SOLUTION: TWO POINTERS
# ============================================================

class Solution:
    def reverseArray(self, arr):
        i = 0
        j = len(arr) - 1

        while i < j:
            arr[i], arr[j] = arr[j], arr[i]
            i += 1
            j -= 1

        return arr


# ============================================================
# DRY RUN
# ============================================================
#
# Input: [1, 2, 3, 4, 5]
#
# Initial: i = 0, j = 4
# Swap arr[0] and arr[4] -> [5, 2, 3, 4, 1]
# Move pointers          -> i = 1, j = 3
# Swap arr[1] and arr[3] -> [5, 4, 3, 2, 1]
# Move pointers          -> i = 2, j = 2
# Stop because i < j is false.
#
# Result: [5, 4, 3, 2, 1]
#
# ============================================================
# COMPLEXITY ANALYSIS
# ============================================================
#
# Time Complexity: O(n)
# About n/2 swaps are performed, which simplifies to O(n).
#
# Auxiliary Space Complexity: O(1)
# Only two pointer variables are used. No extra array is created.
#
# ============================================================
# INTERVIEW EXPLANATION
# ============================================================
#
# "I used the two-pointer technique to reverse the array in-place.
# I initialized one pointer at the beginning and another at the
# end of the array. I swapped the elements at these two positions,
# then moved the first pointer forward and the second pointer
# backward. I repeated this until the pointers met or crossed.
# This reverses the array without using additional memory.
# The time complexity is O(n), and the auxiliary space complexity
# is O(1)."
#
# ============================================================
# COMMON INTERVIEW FOLLOW-UP QUESTIONS
# ============================================================
#
# Q1. Why use while i < j instead of while i <= j?
# A. When both pointers meet at the middle element, it does not
#    need to be swapped. i < j avoids that unnecessary operation.
#
# Q2. Why is this an in-place algorithm?
# A. It modifies the original array and does not create another
#    array to store the reversed elements.
#
# Q3. What happens with an even-length array?
# A. The pointers cross after all pairs have been swapped.
#
# Q4. What happens with an odd-length array?
# A. The pointers meet at the middle element, which stays in place.
#
# Q5. What is the time complexity?
# A. O(n), because approximately n/2 swaps are performed.
#
# Q6. What is the auxiliary space complexity?
# A. O(1), because only a fixed number of variables are used.
#
# Q7. Can Python reverse an array using slicing?
# A. Yes, arr[::-1] creates a reversed copy. It uses O(n) extra
#    space and does not demonstrate in-place reversal.
#
# ============================================================
# EDGE CASES
# ============================================================
#
# []               -> []
# [7]              -> [7]
# [1, 2]           -> [2, 1]
# [1, 2, 3, 4]     -> [4, 3, 2, 1]
# [1, 2, 3, 4, 5]  -> [5, 4, 3, 2, 1]
# [5, 5, 5]        -> [5, 5, 5]
#
# ============================================================
# REVISION CHECKLIST
# ============================================================
#
# [ ] Initialize i at 0.
# [ ] Initialize j at len(arr) - 1.
# [ ] Use while i < j.
# [ ] Swap arr[i] and arr[j].
# [ ] Increment i and decrement j.
# [ ] State O(n) time and O(1) auxiliary space.
#
# MEMORY TRICK:
# Start at both ends -> Swap -> Move inward -> Repeat.
#
# Practice link:
# https://www.geeksforgeeks.org/problems/reverse-an-array/0
#
# ============================================================
