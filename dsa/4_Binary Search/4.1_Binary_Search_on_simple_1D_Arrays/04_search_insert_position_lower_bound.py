# ============================================================
# 40. SEARCH INSERT POSITION - LOWER BOUND
# ============================================================
#
# PROBLEM
# Return the index where target is found in a sorted array.
# If target is absent, return its correct insertion index.
#
# KEY OBSERVATION
# Search Insert Position is the same as Lower Bound.
# Lower Bound = index of the first element >= target.
# If no element is >= target, return n.
#
# EXAMPLE
# arr = [1, 3, 5, 6]
# target = 2
# Answer = 1
#
# ------------------------------------------------------------
# BINARY SEARCH IDEA
# ------------------------------------------------------------
#
# low = 0
# high = n - 1
# lb = n
#
# If arr[mid] >= target:
#   - mid is a possible answer.
#   - Save mid in lb.
#   - Search left for an earlier valid index.
#
# Otherwise:
#   - arr[mid] < target.
#   - Search right.
#
# ------------------------------------------------------------
# VISUAL EXAMPLE
# ------------------------------------------------------------
#
# arr:    [1, 3, 5, 6]
# index:   0  1  2  3
# target:  2
# Insert between 1 and 3, so answer = 1.
#
# ------------------------------------------------------------
# DRY RUN
# ------------------------------------------------------------
#
# arr = [1, 3, 5, 6], target = 2
#
# Initial: low = 0, high = 3, lb = 4
#
# Iteration 1:
# mid = (0 + 3) // 2 = 1
# arr[1] = 3, and 3 >= 2
# lb = 1, high = 0
#
# Iteration 2:
# mid = (0 + 0) // 2 = 0
# arr[0] = 1, and 1 >= 2 is False
# low = 1
#
# Now low = 1 > high = 0.
# Return lb = 1.
#
# ------------------------------------------------------------
# CORRECT CODE
# ------------------------------------------------------------

class Solution:
    def searchInsert(self, arr: list[int], target: int) -> int:
        n = len(arr)
        low = 0
        high = n - 1
        lb = n

        while low <= high:
            mid = (low + high) // 2

            if arr[mid] >= target:
                lb = mid
                high = mid - 1
            else:
                low = mid + 1

        return lb


# ------------------------------------------------------------
# WHY INITIALIZE lb = n?
# ------------------------------------------------------------
#
# Example:
# arr = [1, 3, 5, 6], target = 7
#
# No element is >= 7. The target belongs after the last element.
# Its insertion index is 4, which is n.
# Initializing lb = n handles this case.
#
# ------------------------------------------------------------
# LOWER BOUND vs UPPER BOUND
# ------------------------------------------------------------
#
# Lower Bound: first element >= x
# Condition: arr[mid] >= x
# Save candidate and move left.
#
# Upper Bound: first element > x
# Condition: arr[mid] > x
# Save candidate and move left.
#
# Search Insert Position uses the Lower Bound condition.
#
# ------------------------------------------------------------
# COMPLEXITY
# ------------------------------------------------------------
#
# Time: O(log n), because the search range is halved each time.
# Auxiliary Space: O(1), because only fixed variables are used.
#
# ------------------------------------------------------------
# EDGE CASES
# ------------------------------------------------------------
#
# 1. Target exists:
#    arr = [1, 3, 5, 6], target = 5 -> 2
#
# 2. Target belongs in the middle:
#    arr = [1, 3, 5, 6], target = 2 -> 1
#
# 3. Target is greater than all elements:
#    arr = [1, 3, 5, 6], target = 7 -> 4
#
# 4. Target is smaller than all elements:
#    arr = [1, 3, 5, 6], target = 0 -> 0
#
# 5. Empty array:
#    arr = [], target = 5 -> 0
#
# 6. Single element:
#    arr = [4], target = 4 -> 0
#    arr = [4], target = 7 -> 1
#
# ------------------------------------------------------------
# INTERVIEW EXPLANATION
# ------------------------------------------------------------
#
# I use binary search to find the first index whose value is
# greater than or equal to the target. Whenever I find such an
# element, I save its index and search the left half for an
# earlier valid position. If no such element exists, the target
# should be inserted at index n.
#
# ------------------------------------------------------------
# REVISION CHECKLIST
# ------------------------------------------------------------
#
# [ ] Array is sorted in ascending order.
# [ ] Search Insert Position is Lower Bound.
# [ ] Lower Bound means first element >= target.
# [ ] Initialize lb = n, not n - 1.
# [ ] If arr[mid] >= target, save mid and move left.
# [ ] Otherwise, move right.
# [ ] Return lb.
#
# MEMORY TRICK
# ------------------------------------------------------------
#
# Search Insert = Lower Bound.
# Greater than or equal -> save answer -> go LEFT.
# Smaller -> go RIGHT.
#
# PRACTICE
# ------------------------------------------------------------
#
# LeetCode 35 - Search Insert Position
# https://leetcode.com/problems/search-insert-position/
#
# ------------------------------------------------------------
# TEST CASES
# ------------------------------------------------------------



def run_tests():
    solution = Solution()
    test_cases = [
        ([1, 3, 5, 6], 5, 2),
        ([1, 3, 5, 6], 2, 1),
        ([1, 3, 5, 6], 7, 4),
        ([1, 3, 5, 6], 0, 0),
        ([], 5, 0),
        ([4], 4, 0),
        ([4], 7, 1),
        ([1, 2, 2, 2, 4], 2, 1),
        ([1, 2, 2, 2, 4], 3, 4),
    ]

    for arr, target, expected in test_cases:
        actual = solution.searchInsert(arr, target)
        assert actual == expected, (
            f"Failed: arr={arr}, target={target}, "
            f"expected={expected}, got={actual}"
        )

    print(f"All {len(test_cases)} test cases passed.")


if __name__ == "__main__":
    run_tests()

