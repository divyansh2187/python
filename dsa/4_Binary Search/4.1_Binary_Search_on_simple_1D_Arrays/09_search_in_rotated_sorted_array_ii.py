# Problem 81: Search in Rotated Sorted Array II
# LeetCode 81
#
# Pattern: Modified Binary Search + Duplicate Handling
#
# Problem:
# A non-decreasing sorted array may be rotated at an unknown pivot.
# Duplicates are allowed. Return True if target exists, otherwise False.
#
# Example:
# arr = [2, 5, 6, 0, 0, 1, 2], target = 0
# Output: True
#
# Core idea:
# For distinct values, at least one half of the current search range
# is sorted and can be identified using arr[low] and arr[mid].
# With duplicates, the boundaries can be equal:
#     arr[low] == arr[mid] == arr[high]
# In that situation, we cannot identify the sorted half reliably.
# Shrink both boundaries by one and continue.
#
# Algorithm:
# 1. Calculate mid.
# 2. If arr[mid] == target, return True.
# 3. If arr[low] == arr[mid] == arr[high]:
#    - low += 1
#    - high -= 1
#    - continue
# 4. Otherwise, identify the sorted half.
# 5. Check whether target lies in that half's value range.
# 6. Keep the possible half and discard the other half.
# 7. If the loop finishes, return False.
#
# Why duplicate handling is necessary:
# Example: [1, 0, 1, 1, 1], target = 0
# Equal boundary and middle values do not reveal which half contains
# the rotation pivot. Shrinking both boundaries removes ambiguous
# duplicate values without discarding a distinct target.
#
# Important:
# The equality check arr[mid] == target must come before shrinking
# the boundaries, so a target at mid is not skipped.
#
# Complexity:
# Average/best case: O(log n) when the search range can be halved.
# Worst case: O(n), when many duplicates force boundary shrinking.
# Auxiliary space: O(1).
#
# Edge cases:
# - Empty array
# - One element
# - Target appears once
# - Target appears multiple times
# - Target is absent
# - All values are identical
# - Rotation pivot is difficult to identify due to duplicates
#
# Interview explanation:
# I use modified binary search. If the middle value matches, I return
# True. If low, mid and high are equal, duplicates make it impossible
# to identify the sorted half, so I shrink both boundaries. Otherwise,
# I identify the sorted half and check whether the target belongs to
# its range. If no match is found, I return False.
#
# Memory trick:
# Equal low, mid, high -> shrink both ends.
# Otherwise -> identify sorted half and search its possible range.
#
# ------------------------------------------------------------
# Solution
# ------------------------------------------------------------

class Solution:
    def search(self, arr: list[int], target: int) -> bool:
        n = len(arr)
        low = 0
        high = n - 1

        while low <= high:
            mid = (low + high) // 2

            if arr[mid] == target:
                return True

            if arr[low] == arr[mid] == arr[high]:
                low += 1
                high -= 1
                continue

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

        return False


# ------------------------------------------------------------
# Dry run
# ------------------------------------------------------------
#
# arr = [1, 0, 1, 1, 1], target = 0
#
# Iteration 1:
# low = 0, high = 4, mid = 2
# arr[mid] = 1, arr[low] = 1, arr[high] = 1.
# The three values are equal, so shrink both boundaries.
# low = 1, high = 3.
#
# Iteration 2:
# low = 1, high = 3, mid = 2
# arr[mid] = 1.
# Left half [0, 1] is sorted and target 0 belongs to its range.
# Move high = 1.
#
# Iteration 3:
# low = 1, high = 1, mid = 1
# arr[mid] = 0, so return True.
#
# ------------------------------------------------------------
# Test cases
# ------------------------------------------------------------

def run_tests():
    solution = Solution()

    test_cases = [
        ([2, 5, 6, 0, 0, 1, 2], 0, True),
        ([2, 5, 6, 0, 0, 1, 2], 3, False),
        ([1, 0, 1, 1, 1], 0, True),
        ([1, 1, 1, 1, 1], 2, False),
        ([1, 1, 1, 1, 1], 1, True),
        ([], 0, False),
        ([1], 1, True),
        ([1], 0, False),
        ([3, 1], 1, True),
        ([3, 1], 2, False),
        ([1, 2, 3, 4, 5], 4, True),
        ([4, 5, 6, 7, 0, 1, 2], 0, True),
    ]

    for index, (arr, target, expected) in enumerate(test_cases, start=1):
        actual = solution.search(arr, target)
        assert actual is expected, (
            f"Test {index} failed: expected {expected}, got {actual}"
        )

    print(f"All {len(test_cases)} test cases passed.")


if __name__ == "__main__":
    run_tests()
