# ============================================================
# PROBLEM 08: ROTATE ARRAY — LEETCODE 189
# Pattern: Arrays, Two Pointers, Reversal
# ============================================================
#
# Given nums and a non-negative k, rotate nums to the right by k
# steps. Modify the original list in-place.
#
# Example:
# nums = [1, 2, 3, 4, 5, 6, 7], k = 3
# Result: [5, 6, 7, 1, 2, 3, 4]
#
# ============================================================
# APPROACH 1: POP + INSERT
# ============================================================
#
# Idea:
# Pop the last element and insert it at index 0, k times.
#
# Time: O(n * k) worst case
# Auxiliary space: O(1)
#
# insert(0, value) shifts the existing elements, making this
# approach slower for large arrays. Correct, but not optimal.
#

class SolutionPopInsert:
    def rotate(self, nums: list[int], k: int) -> None:
        if not nums:
            return
        k %= len(nums)

        for _ in range(k):
            value = nums.pop()
            nums.insert(0, value)


# ============================================================
# APPROACH 2: SLICING
# ============================================================
#
# nums[n-k:] gives the last k elements.
# nums[:n-k] gives the first n-k elements.
# Concatenate them in that order to rotate right.
#
# Use nums[:] = ... to update the original list object.
#
# Time: O(n)
# Auxiliary space: O(n), because slices and concatenation
# create temporary lists.
#

class SolutionSlicing:
    def rotate(self, nums: list[int], k: int) -> None:
        if not nums:
            return

        n = len(nums)
        k %= n
        nums[:] = nums[n-k:] + nums[:n-k]


# ============================================================
# APPROACH 3: THREE REVERSALS — OPTIMAL
# ============================================================
#
# Steps for a right rotation:
# 1. Reverse the last k elements.
# 2. Reverse the first n-k elements.
# 3. Reverse the entire array.
#
# Example:
# Initial:                    [1, 2, 3, 4, 5, 6, 7]
# Reverse last 3:             [1, 2, 3, 4, 7, 6, 5]
# Reverse first 4:            [4, 3, 2, 1, 7, 6, 5]
# Reverse entire array:       [5, 6, 7, 1, 2, 3, 4]
#
# Time: O(n)
# Auxiliary space: O(1)
# This is the optimal in-place approach.
#

class Solution:
    def rotate(self, nums: list[int], k: int) -> None:
        if not nums:
            return

        n = len(nums)
        k %= n

        def reverse(low: int, high: int) -> None:
            while low < high:
                nums[low], nums[high] = nums[high], nums[low]
                low += 1
                high -= 1

        reverse(n - k, n - 1)
        reverse(0, n - k - 1)
        reverse(0, n - 1)


# ============================================================
# WHY k = k % n?
# ============================================================
#
# Rotating an array n times restores its original arrangement.
# Example: n = 5, k = 7 -> effective k = 7 % 5 = 2.
# This also handles k = 0 and k being a multiple of n.
#
# ============================================================
# COMPLEXITY COMPARISON
# ============================================================
#
# Approach             Time          Auxiliary Space
# ---------------------------------------------------
# Pop + Insert         O(n * k)      O(1)
# Slicing              O(n)          O(n)
# Three Reversals      O(n)          O(1)
#
# ============================================================
# INTERVIEW EXPLANATION — THREE REVERSALS
# ============================================================
#
# "I use the three-reversal technique to rotate the array to the
# right in-place. First, I normalize k using k modulo n. Then I
# reverse the last k elements, reverse the first n-k elements,
# and finally reverse the entire array. This moves the last k
# elements to the front while preserving the relative order
# within both sections. The algorithm takes O(n) time and O(1)
# auxiliary space."
#
# ============================================================
# COMMON INTERVIEW FOLLOW-UP QUESTIONS
# ============================================================
#
# Q1. Why use k = k % n?
# A. Every n rotations restore the original array, so larger
#    rotation counts can be reduced using the remainder.
#
# Q2. Why does the three-reversal method work?
# A. Reversing the two sections and then the whole array puts
#    the sections in the required order and restores their
#    internal element order.
#
# Q3. Why use nums[:] in the slicing approach?
# A. It updates the original list object rather than making the
#    local variable refer to a different list.
#
# Q4. Why does slicing use O(n) auxiliary space?
# A. Slices and concatenation create temporary lists.
#
# Q5. Why do three reversals use O(1) auxiliary space?
# A. Swaps happen in the original list, using only two indices.
#
# Q6. What if k is zero or a multiple of n?
# A. k % n becomes zero, so the array remains unchanged.
#
# Q7. What if nums is empty?
# A. The early return prevents division by zero.
#
# ============================================================
# TEST CASES
# ============================================================
#
# [1, 2, 3, 4, 5, 6, 7], k = 3
# Expected: [5, 6, 7, 1, 2, 3, 4]
#
# [-1, -100, 3, 99], k = 2
# Expected: [3, 99, -1, -100]
#
# [1, 2, 3, 4, 5], k = 7
# Expected: [4, 5, 1, 2, 3]
#
# [1, 2, 3], k = 0
# Expected: [1, 2, 3]
#
# [1], k = 100
# Expected: [1]
#
# [] , k = 5
# Expected: []
#
# ============================================================
# REVISION CHECKLIST
# ============================================================
#
# [ ] Normalize k with k %= n (after checking for empty input).
# [ ] Understand why pop + insert is O(n * k).
# [ ] Understand why slicing uses O(n) extra space.
# [ ] Memorize the three reversal ranges:
#       reverse(n-k, n-1)
#       reverse(0, n-k-1)
#       reverse(0, n-1)
# [ ] Explain O(n) time and O(1) auxiliary space.
#
# MEMORY TRICK:
# Reverse last part -> Reverse first part -> Reverse whole array.
#
# LeetCode:
# https://leetcode.com/problems/rotate-array/
# ============================================================
