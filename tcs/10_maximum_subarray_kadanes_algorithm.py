# PROBLEM 10: MAXIMUM SUBARRAY — LEETCODE 53
# Pattern: Kadane's Algorithm
#
# Find the largest sum of a non-empty contiguous subarray.
#
# Correct approach:
# At each element, choose between starting a new subarray
# and extending the previous subarray.
#
# current = max(nums[i], current + nums[i])
# maximum = max(maximum, current)
#
# SOLUTION

class Solution:
    def maxSubArray(self, nums: list[int]) -> int:
        current = nums[0]
        maximum = nums[0]

        for i in range(1, len(nums)):
            current = max(nums[i], current + nums[i])
            maximum = max(maximum, current)

        return maximum


# DRY RUN
# Input: [-2, 1, -3, 4, -1, 2, 1, -5, 4]
#
# Start: current = -2, maximum = -2
#
# Element    Current calculation       current    maximum
#   1        max(1, -2 + 1)               1           1
#  -3        max(-3, 1 - 3)              -2           1
#   4        max(4, -2 + 4)               4           4
#  -1        max(-1, 4 - 1)               3           4
#   2        max(2, 3 + 2)                5           5
#   1        max(1, 5 + 1)                6           6
#  -5        max(-5, 6 - 5)               1           6
#   4        max(4, 1 + 4)                5           6
#
# Answer: 6
# Maximum subarray: [4, -1, 2, 1]
#
# WHY IT WORKS
# If starting at the current element is better than extending
# the previous subarray, discard the previous running sum.
# Otherwise, continue extending the previous subarray.
# Initializing with nums[0] correctly handles all-negative arrays.
#
# COMPLEXITY
# Time: O(n) — each element is processed once.
# Auxiliary space: O(1) — only two variables are maintained.
#
# INTERVIEW EXPLANATION
# "I use Kadane's Algorithm. For each element, I compare starting
# a new subarray at that element with extending the previous
# subarray. I keep the larger sum as the current subarray sum,
# then update the overall maximum. Initializing both variables
# with the first element handles arrays containing only negative
# numbers. The algorithm takes O(n) time and O(1) auxiliary space."
#
# COMMON INTERVIEW QUESTIONS
#
# Q1. Why use max(nums[i], current + nums[i])?
# A. It chooses between starting a new subarray and extending
#    the previous one.
#
# Q2. Why initialize with nums[0], not zero?
# A. The subarray must be non-empty. Zero would be wrong when
#    every element is negative.
#
# Q3. Time complexity?
# A. O(n), one pass through the array.
#
# Q4. Auxiliary space?
# A. O(1), only a fixed number of variables.
#
# TEST CASES
# [-2, 1, -3, 4, -1, 2, 1, -5, 4] -> 6
# [1, 2, 5]                         -> 8
# [-2, 1]                           -> 1
# [-3, -2, -5, -1]                  -> -1
# [5]                               -> 5
#
# LeetCode:
# https://leetcode.com/problems/maximum-subarray/
