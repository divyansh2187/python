# Problem 34: Find First and Last Position of Element in Sorted Array
# LeetCode 34
#
# Pattern: Binary Search — Lower Bound + Upper Bound
#
# Problem:
# Given a sorted array and a target, return the first and last positions
# of the target. If the target does not exist, return [-1, -1].
#
# Example:
# arr = [5, 7, 7, 8, 8, 10], target = 8
# Output: [3, 4]
#
# Core idea:
# 1. Lower bound finds the first index whose value is >= target.
# 2. Upper bound finds the first index whose value is > target.
# 3. The last occurrence is upper_bound - 1.
#
# Visual:
# Index:  0  1  2  3  4  5
# Array:  [5, 7, 7, 8, 8, 10]
#                    ^  ^
#                   lb last
#
# Lower bound:
# - Candidate condition: arr[mid] >= target.
# - Save mid and search left for an earlier valid index.
# - This implementation returns -1 if no such index exists.
#
# Upper bound:
# - Candidate condition: arr[mid] > target.
# - Save mid and search left for the first strictly greater element.
# - Returns n if no such element exists.
#
# Important validation:
# A lower bound can exist even when the target is absent.
# Example: [1, 2, 4, 6], target = 3.
# lowerbound returns index 2, but arr[2] is 4, not 3.
# Therefore, check lb == -1 OR arr[lb] != target before continuing.
#
# Why it works:
# The array is sorted, so each binary search can discard half the
# remaining range. The lower bound gives the first target position.
# The upper bound gives the position after the final target occurrence.
#
# Complexity:
# Time: O(log n) for each search; O(log n) overall.
# Auxiliary space: O(1).
#
# Edge cases:
# - Empty array
# - Target smaller than every element
# - Target greater than every element
# - Target absent between existing values
# - Target appears once
# - All elements equal the target
# - Target appears at the first or last position
#
# Interview explanation:
# I perform two binary searches. First, I find the first element >= target.
# If that position is invalid or does not contain the target, I return
# [-1, -1]. Otherwise, I find the first element > target. The answer is
# [lower_bound, upper_bound - 1].
#
# Memory trick:
# Lower bound = first >= target.
# Upper bound = first > target.
# Last occurrence = upper bound - 1.
#
# ------------------------------------------------------------
# Solution
# ------------------------------------------------------------

class Solution:

    def lowerbound(self, arr: list[int], target: int) -> int:
        n = len(arr)
        lw = -1
        low = 0
        high = n - 1

        while low <= high:
            mid = (low + high) // 2

            if arr[mid] >= target:
                lw = mid
                high = mid - 1
            else:
                low = mid + 1

        return lw

    def upperbound(self, arr: list[int], target: int) -> int:
        n = len(arr)
        up = n
        low = 0
        high = n - 1

        while low <= high:
            mid = (low + high) // 2

            if arr[mid] > target:
                up = mid
                high = mid - 1
            else:
                low = mid + 1

        return up

    def searchRange(self, arr: list[int], target: int) -> list[int]:
        lb = self.lowerbound(arr, target)

        if lb == -1 or arr[lb] != target:
            return [-1, -1]

        up = self.upperbound(arr, target)
        return [lb, up - 1]


# ------------------------------------------------------------
# Dry run
# ------------------------------------------------------------
#
# arr = [5, 7, 7, 8, 8, 10], target = 8
#
# Lower bound:
# - First value >= 8 is at index 3.
# - Therefore lb = 3.
#
# Upper bound:
# - First value > 8 is 10 at index 5.
# - Therefore up = 5.
#
# Final answer = [lb, up - 1] = [3, 4].
#
# Missing-target example:
# arr = [1, 2, 4, 6, 8], target = 3
# - lowerbound returns index 2 because arr[2] = 4 is the first value >= 3.
# - arr[2] != 3, so the method returns [-1, -1].
#
# ------------------------------------------------------------
# Test cases
# ------------------------------------------------------------

def run_tests():
    solution = Solution()
    test_cases = [
        ([5, 7, 7, 8, 8, 10], 8, [3, 4]),
        ([5, 7, 7, 8, 8, 10], 6, [-1, -1]),
        ([], 0, [-1, -1]),
        ([1, 2, 3, 4, 5], 1, [0, 0]),
        ([1, 2, 3, 4, 5], 5, [4, 4]),
        ([1, 2, 3, 4, 5], 0, [-1, -1]),
        ([1, 2, 3, 4, 5], 6, [-1, -1]),
        ([2, 2, 2, 2], 2, [0, 3]),
        ([1, 2, 4, 6, 8], 3, [-1, -1]),
        ([1, 2, 4, 6, 8], 4, [2, 2]),
    ]

    for index, (arr, target, expected) in enumerate(test_cases, start=1):
        actual = solution.searchRange(arr, target)
        assert actual == expected, (
            f"Test {index} failed: expected {expected}, got {actual}"
        )

    print(f"All {len(test_cases)} test cases passed.")


if __name__ == "__main__":
    run_tests()
