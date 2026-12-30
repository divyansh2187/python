# Problem 43: Count Frequency in a Sorted Array
# Pattern: Binary Search — Lower Bound + Upper Bound
#
# Problem:
# Given a sorted array and a target, return how many times the target
# occurs in the array.
#
# Example:
# arr = [1, 2, 2, 2, 3, 4], target = 2
# Output: 3
#
# Core idea:
# In a sorted array, all occurrences of a target are next to each other.
# Use two binary searches:
# 1. Lower bound: first index whose value is >= target.
# 2. Upper bound: first index whose value is > target.
# The frequency is upper_bound - lower_bound.
#
# Visual:
# Index:  0  1  2  3  4  5
# Array:  [1, 2, 2, 2, 3, 4]
#           ^        ^
#          lb        up
#
# Lower bound:
# - If arr[mid] >= target, save mid and search left.
# - Otherwise, search right.
# - This implementation returns -1 if no value is >= target.
#
# Upper bound:
# - If arr[mid] > target, save mid and search left.
# - Otherwise, search right.
# - Returns n if no value is > target.
#
# Why the formula works:
# The target occupies the index interval [lb, up).
# The number of positions in that interval is up - lb.
#
# Important note about the missing-target check:
# If lb == -1, no element is >= target, so the target cannot exist.
# If lb is a valid index, the sorted-array lower-bound property means
# arr[lb] is the first value >= target. If it is greater than target,
# the target is absent. The implementation below includes this equality
# check for safety and clarity.
#
# Complexity:
# Lower bound: O(log n) time.
# Upper bound: O(log n) time.
# Overall: O(log n) time and O(1) auxiliary space.
#
# Edge cases:
# - Empty array
# - Target smaller than every element
# - Target greater than every element
# - Target absent between two values
# - Target appears once
# - Every element equals the target
# - Target appears at the beginning or end
#
# Interview explanation:
# Since the array is sorted, I find the first position where the target
# could appear using lower bound, and the first position after its
# occurrences using upper bound. Their difference gives the frequency.
# If the lower-bound position is invalid or does not contain the target,
# the frequency is zero.
#
# Memory trick:
# Frequency = first index > target - first index >= target.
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

    def countFreq(self, arr: list[int], target: int) -> int:
        lb = self.lowerbound(arr, target)

        if lb < 0 or arr[lb] != target:
            return 0

        up = self.upperbound(arr, target)
        return up - lb


# ------------------------------------------------------------
# Dry run
# ------------------------------------------------------------
#
# arr = [1, 2, 2, 2, 3, 4], target = 2
#
# Lower bound:
# - First value >= 2 is at index 1.
# - lb = 1.
#
# Upper bound:
# - First value > 2 is 3 at index 4.
# - up = 4.
#
# Frequency = up - lb = 4 - 1 = 3.
#
# Missing-target example:
# arr = [1, 3, 5, 7], target = 4
# - Lower bound is index 2, where arr[2] = 5.
# - Since arr[lb] != target, return 0.
#
# ------------------------------------------------------------
# Test cases
# ------------------------------------------------------------

def run_tests():
    solution = Solution()

    test_cases = [
        ([1, 2, 2, 2, 3, 4], 2, 3),
        ([1, 2, 3, 4, 5], 3, 1),
        ([1, 2, 3, 4, 5], 6, 0),
        ([1, 2, 3, 4, 5], 0, 0),
        ([1, 3, 5, 7], 4, 0),
        ([], 2, 0),
        ([2, 2, 2, 2], 2, 4),
        ([1, 1, 2, 2, 2, 3], 1, 2),
        ([1, 2, 2, 3, 3, 3], 3, 3),
        ([5], 5, 1),
    ]

    for index, (arr, target, expected) in enumerate(test_cases, start=1):
        actual = solution.countFreq(arr, target)
        assert actual == expected, (
            f"Test {index} failed: expected {expected}, got {actual}"
        )

    print(f"All {len(test_cases)} test cases passed.")


if __name__ == "__main__":
    run_tests()
