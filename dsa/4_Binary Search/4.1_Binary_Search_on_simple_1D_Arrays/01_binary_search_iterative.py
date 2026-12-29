# 37. BINARY SEARCH — ITERATIVE AND RECURSIVE APPROACHES
#
# Pattern:
# Binary Search | Sorted Array | Divide and Conquer
#
# PROBLEM STATEMENT
# Given a sorted array arr and a target value target, return the index of
# target if it exists. Otherwise, return -1.
#
# Example:
# arr = [-1, 0, 3, 5, 9, 12]
# target = 9
# Output = 4
#
# IMPORTANT:
# Standard binary search requires the input array to be sorted.
#
#
# CORE IDEA
# Binary search repeatedly divides the current search range into two halves.
#
# 1. Calculate the middle index.
# 2. If the middle element equals the target, return its index.
# 3. If the middle element is smaller than the target, search the right half.
# 4. If the middle element is greater than the target, search the left half.
#
# Both approaches use the same logic:
# - Iterative approach: repeats using a while loop.
# - Recursive approach: repeats by calling the helper function.
#
#
# APPROACH 1: ITERATIVE BINARY SEARCH
#
# Code:
class Solution:
    def search_iterative(self, arr: list[int], target: int) -> int:
        n = len(arr)
        low = 0
        high = n - 1

        while low <= high:
            mid = (low + high) // 2

            if arr[mid] == target:
                return mid
            elif arr[mid] > target:
                high = mid - 1
            else:
                low = mid + 1

        return -1

#
# ITERATIVE APPROACH — EXPLANATION
#
# n = len(arr)
#     Stores the number of elements.
#
# low = 0
#     Starts at the first valid index.
#
# high = n - 1
#     Starts at the last valid index.
#
# while low <= high
#     Continues while the search range contains at least one index.
#
# mid = (low + high) // 2
#     Finds the middle index. Use // so the result is an integer.
#
# if arr[mid] == target
#     The target is found, so return the middle index.
#
# elif arr[mid] > target
#     The middle value is too large. Search the left half by setting
#     high = mid - 1.
#
# else
#     The middle value is too small. Search the right half by setting
#     low = mid + 1.
#
# return -1
#     The loop ends when low becomes greater than high. The target is absent.
#
#
# ITERATIVE VISUAL EXAMPLE
#
# arr = [1, 3, 5, 7, 9, 11]
# target = 9
#
# Index:  0   1   2   3   4   5
# Value:  1   3   5   7   9  11
#         L       M           H
#
# First middle:
# mid = (0 + 5) // 2 = 2
# arr[2] = 5
# Since 5 < 9, update low = mid + 1 = 3.
#
# Index:  0   1   2   3   4   5
# Value:  1   3   5   7   9  11
#                     L   M   H
#
# Second middle:
# mid = (3 + 5) // 2 = 4
# arr[4] = 9
# Target found. Return 4.
#
#
# ITERATIVE DRY RUN
#
# Step | low | high | mid | arr[mid] | Decision
# 1    | 0   | 5    | 2   | 5        | 5 < 9, set low = 3
# 2    | 3   | 5    | 4   | 9        | Found, return 4
#
#
# APPROACH 2: RECURSIVE BINARY SEARCH
#
# Code:
class RecursiveSolution:
    def search_recursive(self, arr: list[int], target: int) -> int:
        n = len(arr)
        low = 0
        high = n - 1

        def recurrr(low, high, target):
            if low > high:
                return -1

            mid = (low + high) // 2

            if arr[mid] == target:
                return mid
            elif arr[mid] < target:
                return recurrr(mid + 1, high, target)
            else:
                return recurrr(low, mid - 1, target)

        return recurrr(low, high, target)

#
# RECURSIVE APPROACH — EXPLANATION
#
# Base case:
# if low > high:
#     return -1
#
# When low becomes greater than high, no search positions remain.
#
# Middle index:
# mid = (low + high) // 2
#
# If arr[mid] equals target:
#     Return mid because the target is found.
#
# If arr[mid] is smaller than target:
#     Search the right half using recurrr(mid + 1, high, target).
#
# Otherwise:
#     Search the left half using recurrr(low, mid - 1, target).
#
# IMPORTANT:
# Use return before each recursive call. This passes the result back
# through the earlier calls.
#
# The main method must also return the helper result:
# return recurrr(low, high, target)
#
#
# RECURSION FLOW
#
# arr = [1, 3, 5, 7, 9, 11]
# target = 9
#
# search(0, 5)
#       |
#       mid = 2
#       arr[2] = 5
#       5 < 9
#       |
#       v
# search(3, 5)
#       |
#       mid = 4
#       arr[4] = 9
#       |
#       v
#    return 4
#
#
# RECURSIVE DRY RUN
#
# Call | low | high | mid | arr[mid] | Action
# 1    | 0   | 5    | 2   | 5        | Search right half
# 2    | 3   | 5    | 4   | 9        | Return 4
#
#
# COMPLEXITY ANALYSIS
#
# Iterative approach:
# - Best-case time: O(1), when the first middle element is the target.
# - Average/worst-case time: O(log n), because the range is halved each time.
# - Auxiliary space: O(1), because only a fixed number of variables are used.
#
# Recursive approach:
# - Best-case time: O(1), when the first middle element is the target.
# - Average/worst-case time: O(log n).
# - Auxiliary space: O(log n), due to recursive call-stack frames.
#
#
# ITERATIVE VS RECURSIVE
#
# Feature             | Iterative       | Recursive
# Repetition          | while loop      | Function calls
# Time complexity     | O(log n)        | O(log n)
# Auxiliary space     | O(1)            | O(log n)
# Stopping condition  | low > high      | Base case low > high
# Stack usage         | Constant        | O(log n)
#
# Interview takeaway:
# Both approaches have logarithmic time complexity. The iterative approach
# uses less auxiliary space because it does not create recursive stack frames.
#
#
# WHY BINARY SEARCH WORKS
#
# The array is sorted.
# - If arr[mid] < target, all values to the left of mid are also too small.
# - If arr[mid] > target, all values to the right of mid are also too large.
# Therefore, half of the remaining range can be discarded after each check.
#
#
# COMMON MISTAKES
#
# 1. Wrong iterative loop condition:
#    Incorrect: while low >= high
#    Correct:   while low <= high
#
# 2. Wrong recursive base case:
#    Correct: if low > high: return -1
#
# 3. Forgetting return before a recursive call:
#    Incorrect: recurrr(mid + 1, high, target)
#    Correct:   return recurrr(mid + 1, high, target)
#
# 4. Not returning the helper result from the main method:
#    Correct: return recurrr(low, high, target)
#
# 5. Not excluding the middle index:
#    Use mid + 1 or mid - 1 because mid has already been checked.
#
# 6. Using / instead of //:
#    Use integer division to calculate an array index.
#
# 7. Not updating low or high:
#    Every unsuccessful iteration must reduce the search range.
#
#
# COMMON INTERVIEW QUESTIONS
#
# Q1. Why must the array be sorted?
# A. Sorted order tells us which half cannot contain the target.
#
# Q2. Why is binary search O(log n)?
# A. The remaining search range is approximately halved after every comparison.
#
# Q3. Which approach uses less auxiliary space?
# A. Iterative uses O(1); recursive uses O(log n) call-stack space.
#
# Q4. What happens with an empty array?
# A. Both approaches return -1 because the initial search range is empty.
#
# Q5. Can binary search work on a descending array?
# A. Yes, but the comparison directions must be reversed.
#
#
# EDGE CASES
#
# Empty array:             []                  target 5  -> -1
# One element, found:      [7]                 target 7  -> 0
# One element, absent:     [7]                 target 3  -> -1
# First index:             [1, 3, 5]           target 1  -> 0
# Last index:              [1, 3, 5]           target 5  -> 2
# Target absent:           [1, 3, 5]           target 4  -> -1
# Negative values:         [-8, -3, 0, 4]      target -3 -> 1
#
#
# REVISION CHECKLIST
#
# [ ] Input array is sorted.
# [ ] low starts at 0.
# [ ] high starts at len(arr) - 1.
# [ ] Iterative condition is low <= high.
# [ ] Recursive base case is low > high.
# [ ] Middle index uses //.
# [ ] Right search uses mid + 1.
# [ ] Left search uses mid - 1.
# [ ] Recursive calls use return.
# [ ] Both approaches return -1 when target is absent.
#
#
# MEMORY TRICK
#
# Equal   -> return.
# Greater -> move high left.
# Smaller -> move low right.
#
# Recursion:
# Base case -> compare middle -> return the smaller search.
#
#
# PRACTICE LINK
#
# LeetCode 704 — Binary Search:
# https://leetcode.com/problems/binary-search/
#
#
# TEST CASES
#
# The tests below check both implementations against the same expected result.
class TestSolution:
    def search_iterative(self, arr: list[int], target: int) -> int:
        low = 0
        high = len(arr) - 1

        while low <= high:
            mid = (low + high) // 2

            if arr[mid] == target:
                return mid
            elif arr[mid] > target:
                high = mid - 1
            else:
                low = mid + 1

        return -1



    

    def search_recursive(self, arr: list[int], target: int) -> int:
        def recurrr(low, high):
            if low > high:
                return -1

            mid = (low + high) // 2

            if arr[mid] == target:
                return mid
            elif arr[mid] < target:
                return recurrr(mid + 1, high)
            else:
                return recurrr(low, mid - 1)

        return recurrr(0, len(arr) - 1)


solution = TestSolution()

test_cases = [
    ([-1, 0, 3, 5, 9, 12], 9, 4),
    ([-1, 0, 3, 5, 9, 12], 2, -1),
    ([7], 7, 0),
    ([7], 3, -1),
    ([], 5, -1),
    ([1, 3, 5, 7, 9], 1, 0),
    ([1, 3, 5, 7, 9], 9, 4),
    ([-8, -3, 0, 4], -3, 1),
]

for arr, target, expected in test_cases:
    iterative_result = solution.search_iterative(arr, target)
    recursive_result = solution.search_recursive(arr, target)

    assert iterative_result == expected, (
        f"Iterative failed: arr={arr}, target={target}, "
        f"expected={expected}, got={iterative_result}"
    )
    assert recursive_result == expected, (
        f"Recursive failed: arr={arr}, target={target}, "
        f"expected={expected}, got={recursive_result}"
    )

print("All 8 test cases passed for both approaches.")

