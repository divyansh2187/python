# Problem 33: Search in Rotated Sorted Array
# LeetCode 33
#
# Pattern: Modified Binary Search
#
# Problem:
# An ascending sorted array has been rotated at an unknown pivot.
# Return the target index, or -1 if the target is absent.
# Assumption: all array values are distinct.
#
# Example:
# arr = [4, 5, 6, 7, 0, 1, 2], target = 0
# Output: 4
#
# Core idea:
# At least one half of the current search range is sorted.
# Identify that half, check whether the target lies in its value range,
# and discard the half that cannot contain the target.
#
# Left half sorted:
# - Check arr[low] <= target < arr[mid].
# - If true, move high to mid - 1.
# - Otherwise, move low to mid + 1.
#
# Right half sorted:
# - Check arr[mid] < target <= arr[high].
# - If true, move low to mid + 1.
# - Otherwise, move high to mid - 1.
#
# The strict comparisons around arr[mid] are intentional because
# arr[mid] == target is checked before these conditions.
#
# Why it works:
# A rotation breaks the sorted order at one pivot. However, for distinct
# values, at least one half of every current search interval is sorted.
# Its minimum and maximum tell us whether the target can be inside it.
#
# Complexity:
# Time: O(log n)
# Auxiliary space: O(1)
#
# Edge cases:
# - Empty array
# - One element
# - Target at either end
# - Target absent
# - Array not rotated
# - Rotation by one position
#
# Note:
# With duplicate values, identifying the sorted half can be ambiguous.
# The worst-case time can then degrade to O(n).
#
# Interview explanation:
# I use modified binary search. At each step, I identify the sorted half,
# check whether the target belongs to its value range, and discard the
# half that cannot contain the target. If no match is found, return -1.
#
# Memory trick:
# Identify sorted half -> check target range -> discard one half.
#
# ------------------------------------------------------------
# Solution
# ------------------------------------------------------------

class Solution:
    def search(self, arr: list[int], target: int) -> int:
        n = len(arr)
        low = 0
        high = n - 1

        while low <= high:
            mid = (low + high) // 2

            if arr[mid] == target:
                return mid

            elif arr[low] <= arr[mid]:
                if arr[low] <= target < arr[mid]:
                    high = mid - 1
                else:
                    low = mid + 1

            else:
                if arr[mid] < target <= arr[high]:
                    low = mid + 1
                else:
                    high = mid - 1

        return -1


# ------------------------------------------------------------
# Dry run
# ------------------------------------------------------------
#
# arr = [4, 5, 6, 7, 0, 1, 2], target = 0
#
# Iteration 1:
# low = 0, high = 6, mid = 3, arr[mid] = 7.
# Left half is sorted. Target 0 is not in [4, 7).
# Move low to 4.
#
# Iteration 2:
# low = 4, high = 6, mid = 5, arr[mid] = 1.
# Left half [0, 1] is sorted. Target 0 is in [0, 1).
# Move high to 4.
#
# Iteration 3:
# low = high = mid = 4, arr[mid] = 0.
# Return index 4.
#
# ------------------------------------------------------------
# Test cases
# ------------------------------------------------------------

def run_tests():
    solution = Solution()
    test_cases = [
        ([4, 5, 6, 7, 0, 1, 2], 0, 4),
        ([4, 5, 6, 7, 0, 1, 2], 3, -1),
        ([1], 0, -1),
        ([1], 1, 0),
        ([1, 3], 3, 1),
        ([3, 1], 3, 0),
        ([5, 1, 3], 5, 0),
        ([5, 1, 3], 3, 2),
        ([1, 2, 3, 4, 5, 6], 4, 3),
        ([6, 7, 1, 2, 3, 4, 5], 6, 0),
        ([6, 7, 1, 2, 3, 4, 5], 5, 6),
        ([], 1, -1),
    ]

    for index, (arr, target, expected) in enumerate(test_cases, start=1):
        actual = solution.search(arr, target)
        assert actual == expected, (
            f"Test {index} failed: expected {expected}, got {actual}"
        )

    print(f"All {len(test_cases)} test cases passed.")


if __name__ == "__main__":
    run_tests()
