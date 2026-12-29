# ============================================================
# 39. UPPER BOUND - BINARY SEARCH
# ============================================================
#
# PROBLEM
# Given a sorted array arr, a value x, and the array size n,
# return the index of the first element that is strictly greater
# than x.
#
# If no element is greater than x, return n.
#
# EXAMPLE
# arr = [1, 2, 2, 2, 4, 6, 10]
# x = 2
#
# Upper Bound = 4
# Why? arr[4] = 4 is the first element strictly greater than 2.
#
# IMPORTANT DEFINITION
# Upper Bound is the first index where:
# arr[index] > x
#
# It is NOT the first element greater than or equal to x.
# That definition belongs to Lower Bound.
#
# ------------------------------------------------------------
# BINARY SEARCH IDEA
# ------------------------------------------------------------
#
# low = 0
# high = n - 1
# ub = n
#
# We initially store n because if no element is greater than x,
# the required answer is n.
#
# At every step:
#
# 1. Calculate mid.
# 2. If arr[mid] > x:
#       - mid can be a possible answer.
#       - Save mid in ub.
#       - Search left for an earlier valid index.
#       - high = mid - 1
# 3. Otherwise:
#       - arr[mid] is less than or equal to x.
#       - The answer must be on the right.
#       - low = mid + 1
#
# ------------------------------------------------------------
# VISUAL EXAMPLE
# ------------------------------------------------------------
#
# arr = [1, 2, 2, 2, 4, 6, 10]
# x = 2
#
# Index:  0  1  2  3  4  5   6
# Value:  1  2  2  2  4  6  10
#                     ^
#                     |
#              Upper Bound = 4
#
# ------------------------------------------------------------
# DRY RUN
# ------------------------------------------------------------
#
# arr = [1, 2, 2, 2, 4, 6, 10], x = 2
#
# Initial:
# low = 0, high = 6, ub = 7
#
# Iteration 1:
# mid = (0 + 6) // 2 = 3
# arr[3] = 2
# 2 > 2 is False
# low = mid + 1 = 4
#
# Iteration 2:
# mid = (4 + 6) // 2 = 5
# arr[5] = 6
# 6 > 2 is True
# ub = 5
# high = mid - 1 = 4
#
# Iteration 3:
# mid = (4 + 4) // 2 = 4
# arr[4] = 4
# 4 > 2 is True
# ub = 4
# high = mid - 1 = 3
#
# Now low = 4 and high = 3.
# The loop stops and returns ub = 4.
#
# ------------------------------------------------------------
# CORRECT CODE
# ------------------------------------------------------------

def upperBound(arr: list[int], x: int, n: int) -> int:
    low = 0
    high = n - 1
    ub = n

    while low <= high:
        mid = (low + high) // 2

        if arr[mid] > x:
            ub = mid
            high = mid - 1
        else:
            low = mid + 1

    return ub


# ------------------------------------------------------------
# WHY DO WE MOVE LEFT AFTER FINDING A CANDIDATE?
# ------------------------------------------------------------
#
# When arr[mid] > x, mid is a valid answer.
# But there may be another element greater than x at an earlier
# index. So we save mid and continue searching the left half.
#
# ------------------------------------------------------------
# LOWER BOUND vs UPPER BOUND vs FLOOR
# ------------------------------------------------------------
#
# Lower Bound:
# First element >= x
# Condition: arr[mid] >= x
# Save answer and move left.
#
# Upper Bound:
# First element > x
# Condition: arr[mid] > x
# Save answer and move left.
#
# Floor:
# Last element <= x
# Condition: arr[mid] <= x
# Save answer and move right.
#
# ------------------------------------------------------------
# COMPLEXITY
# ------------------------------------------------------------
#
# Time Complexity: O(log n)
# Each iteration reduces the search space by approximately half.
#
# Auxiliary Space: O(1)
# Only a fixed number of variables are used.
#
# ------------------------------------------------------------
# EDGE CASES
# ------------------------------------------------------------
#
# 1. Empty array:
#    arr = [], x = 5, n = 0
#    Answer = 0
#
# 2. Every element is <= x:
#    arr = [1, 2, 3], x = 3
#    Answer = 3
#
# 3. Every element is > x:
#    arr = [4, 5, 6], x = 2
#    Answer = 0
#
# 4. Duplicate values:
#    arr = [1, 2, 2, 2, 4], x = 2
#    Answer = 4
#
# 5. x is smaller than all elements:
#    arr = [3, 5, 7], x = 1
#    Answer = 0
#
# ------------------------------------------------------------
# INTERVIEW EXPLANATION
# ------------------------------------------------------------
#
# I use binary search to find the first element strictly greater
# than x. Whenever the middle element is greater than x, I store
# its index as a candidate and move left to find an earlier
# possible answer. Otherwise, I move right. If no valid element
# exists, the initial answer n is returned.
#
# ------------------------------------------------------------
# REVISION CHECKLIST
# ------------------------------------------------------------
#
# [ ] Array must be sorted in ascending order.
# [ ] Upper Bound means strictly greater than x.
# [ ] Initialize ub = n.
# [ ] If arr[mid] > x, save mid and move left.
# [ ] Otherwise, move right.
# [ ] Return ub.
#
# MEMORY TRICK
# ------------------------------------------------------------
#
# UPPER = STRICTLY GREATER
# Greater found -> save answer -> go LEFT.
# Not greater -> go RIGHT.
#
# PRACTICE
# ------------------------------------------------------------
#
# Search for: Upper Bound in a Sorted Array
# https://www.geeksforgeeks.org/problems/implement-upper-bound/1
#
# ------------------------------------------------------------
# TEST CASES
# ------------------------------------------------------------



def run_tests():
    test_cases = [
        ([1, 2, 2, 2, 4, 6, 10], 2, 7, 4),
        ([1, 2, 3, 4, 5], 3, 5, 3),
        ([1, 2, 3], 3, 3, 3),
        ([4, 5, 6], 2, 3, 0),
        ([], 5, 0, 0),
        ([1, 1, 1, 1], 1, 4, 4),
        ([1, 3, 5, 7], 4, 4, 2),
        ([3, 5, 7], 1, 3, 0),
        ([3, 5, 7], 9, 3, 3),
        ([2, 2, 2, 3, 3, 4], 2, 6, 3),
    ]

    for arr, x, n, expected in test_cases:
        actual = upperBound(arr, x, n)
        assert actual == expected, (
            f"Failed: arr={arr}, x={x}, expected={expected}, got={actual}"
        )

    print(f"All {len(test_cases)} test cases passed.")


if __name__ == "__main__":
    run_tests()
