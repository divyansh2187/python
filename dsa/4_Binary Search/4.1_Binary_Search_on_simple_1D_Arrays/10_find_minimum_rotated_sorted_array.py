# Problem 153: Find Minimum in Rotated Sorted Array
# LeetCode 153
#
# Pattern: Modified Binary Search
#
# Problem:
# An ascending sorted array of distinct values has been rotated.
# Return the minimum element.
#
# Example:
# arr = [4, 5, 6, 7, 0, 1, 2]
# Output: 0
#
# Core idea:
# Maintain the search range [low, high] and a candidate named lowest.
#
# 1. If arr[low] <= arr[high], the entire remaining range is sorted.
#    Its minimum is arr[low]. Save it and stop.
# 2. Otherwise, calculate mid.
# 3. If arr[mid] < arr[high], the right portion is sorted.
#    Save arr[mid] and move high to mid - 1.
# 4. Otherwise, save arr[low] and move low to mid + 1.
#
# Why it works:
# A rotated sorted array has one pivot where the values wrap around.
# Comparing arr[mid] with arr[high] tells us which portion is sorted
# and where the minimum can be found. Each iteration removes a portion
# of the search range while preserving the minimum candidate.
#
# Complexity:
# Time: O(log n)
# Auxiliary space: O(1)
#
# Assumption:
# The problem guarantees a non-empty array with distinct elements.
#
# Edge cases:
# - One element
# - Already sorted array
# - Rotation by one position
# - Minimum at the final index
#
# Interview explanation:
# I use modified binary search. If the current range is sorted, its
# first element is the minimum. Otherwise, I compare the middle and
# high values to identify the sorted portion, save its minimum
# candidate, and discard that portion. I repeat until the range is
# sorted.
#
# Memory trick...............:
# Sorted range -> take arr[low].
# Otherwise compare arr[mid] with arr[high].
#
# ------------------------------------------------------------
# Solution
# ------------------------------------------------------------

class Solution:
    def findMin(self, arr: list[int]) -> int:
        n = len(arr)
        low = 0
        high = n - 1
        lowest = float("inf")

        while low <= high:
            if arr[low] <= arr[high]:
                lowest = min(lowest, arr[low])
                break

            mid = (low + high) // 2

            if arr[mid] < arr[high]:
                lowest = min(lowest, arr[mid])
                high = mid - 1
            else:
                lowest = min(lowest, arr[low])
                low = mid + 1

        return lowest


# ------------------------------------------------------------
# Dry run
# ------------------------------------------------------------
#
# arr = [4, 5, 6, 7, 0, 1, 2]
#
# Iteration 1:
# low = 0, high = 6, mid = 3
# arr[mid] = 7 > arr[high] = 2.
# Save arr[low] = 4 and move low to 4.
#
# Iteration 2:
# low = 4, high = 6.
# arr[low] = 0 <= arr[high] = 2.
# The remaining range is sorted. Save 0 and stop.
#
# Output: 0
#
# Already-sorted example:
# arr = [1, 2, 3, 4, 5]
# arr[low] <= arr[high], so the minimum is 1 immediately.
#
# ------------------------------------------------------------
# Test cases
# ------------------------------------------------------------

def run_tests():
    solution = Solution()
    test_cases = [
        ([4, 5, 6, 7, 0, 1, 2], 0),
        ([3, 4, 5, 1, 2], 1),
        ([11, 13, 15, 17], 11),
        ([2, 1], 1),
        ([1], 1),
        ([5, 1, 2, 3, 4], 1),
        ([3, 1, 2], 1),
        ([2, 3, 4, 5, 1], 1),
        ([7, 8, 9, 1, 2, 3, 4, 5, 6], 1),
        ([10, 20, 30, 40, 50], 10),
    ]

    for index, (arr, expected) in enumerate(test_cases, start=1):
        actual = solution.findMin(arr)
        assert actual == expected, (
            f"Test {index} failed: expected {expected}, got {actual}"
        )

    print(f"All {len(test_cases)} test cases passed.")


if __name__ == "__main__":
    run_tests()
