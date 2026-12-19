# ============================================================
# PROBLEM 16: REVERSE SUBARRAY
# Pattern: Two Pointers — Opposite Direction + Recursion
# ============================================================
#
# Problem:
# Reverse the part of an array between positions l and r.
# The given positions use 1-based indexing.
#
# Example:
# Input:  arr = [1, 2, 3, 4, 5, 6, 7], l = 2, r = 4
# Output: [1, 4, 3, 2, 5, 6, 7]
#
# APPROACH:
# 1. Convert l and r to Python indexes by subtracting 1.
# 2. Set low to the first index and high to the last index.
# 3. If low >= high, stop.
# 4. Swap arr[low] and arr[high].
# 5. Move low forward and high backward.
# 6. Repeat until the pointers meet or cross.
#
# WHY IT WORKS:
# Each swap places the two outside elements in their reversed
# positions. Moving inward handles the next pair. When the
# pointers meet or cross, all required pairs have been swapped.
#
# ============================================================
# SOLUTION 1: RECURSIVE TWO POINTERS
# ============================================================

class Solution:
    def reverseSubArray(self, arr, l, r):
        # Convert 1-based positions to Python's 0-based indexes.
        low = l - 1
        high = r - 1

        def rec(low, high):
            # Base case: no pair remains to be swapped.
            if low >= high:
                return

            arr[low], arr[high] = arr[high], arr[low]
            rec(low + 1, high - 1)

        rec(low, high)
        return arr


# ============================================================
# DRY RUN: RECURSIVE SOLUTION
# ============================================================
#
# Input:
# arr = [1, 2, 3, 4, 5, 6, 7], l = 2, r = 4
#
# Convert indexes:
# low = 2 - 1 = 1
# high = 4 - 1 = 3
#
# Initial array: [1, 2, 3, 4, 5, 6, 7]
#
# Call rec(1, 3):
# Swap arr[1] and arr[3].
# Array: [1, 4, 3, 2, 5, 6, 7]
# Next call: rec(2, 2)
#
# Call rec(2, 2):
# low >= high, so stop.
#
# Result: [1, 4, 3, 2, 5, 6, 7]
#
# ============================================================
# SOLUTION 2: ITERATIVE TWO POINTERS (SPACE-OPTIMAL)
# ============================================================

class IterativeSolution:
    def reverseSubArray(self, arr, l, r):
        low = l - 1
        high = r - 1

        while low < high:
            arr[low], arr[high] = arr[high], arr[low]
            low += 1
            high -= 1

        return arr


# ============================================================
# COMPLEXITY ANALYSIS
# ============================================================
#
# Let k = r - l + 1, the number of elements in the subarray.
#
# RECURSIVE SOLUTION:
# Time Complexity: O(k)
# About k/2 swaps are performed. Big-O ignores the constant
# factor 1/2, so the time complexity is O(k).
#
# Auxiliary Space Complexity: O(k)
# Recursive calls use the call stack. The maximum recursion
# depth is about k/2, which simplifies to O(k).
#
# ITERATIVE SOLUTION:
# Time Complexity: O(k)
# About k/2 swaps are performed, so the time complexity is O(k).
#
# Auxiliary Space Complexity: O(1)
# Only a fixed number of variables are used. No extra array or
# growing recursive call stack is needed.
#
# ============================================================
# INTERVIEW EXPLANATION
# ============================================================
#
# "I used the two-pointer technique to reverse the subarray.
# Since the problem gives 1-based positions, I subtract 1 from
# l and r to convert them to Python indexes. I place one pointer
# at the start of the selected range and another at the end.
# I swap their elements and move both pointers inward until
# they meet or cross. The time complexity is O(k). The iterative
# solution uses O(1) auxiliary space."
#
# ============================================================
# COMMON INTERVIEW FOLLOW-UP QUESTIONS
# ============================================================
#
# Q1. Why subtract 1 from l and r?
# A. The problem uses 1-based positions, while Python uses
#    0-based indexes.
#
# Q2. Why stop when low >= high?
# A. When the pointers meet, the middle element does not need
#    swapping. When they cross, all pairs have been swapped.
#
# Q3. Why move both pointers inward?
# A. The next pair to reverse is just inside the pair we swapped.
#
# Q4. What is the time complexity?
# A. O(k), where k = r - l + 1. There are about k/2 swaps.
#
# Q5. What is the recursive auxiliary space complexity?
# A. O(k), because recursive calls use the call stack.
#
# Q6. What is the iterative auxiliary space complexity?
# A. O(1), because only a fixed number of variables are used.
#
# Q7. Which approach uses less auxiliary space?
# A. Iteration uses O(1), while recursion uses O(k) call-stack
#    space. Both have O(k) time complexity.
#
# Q8. Is O(k/2) the final Big-O time complexity?
# A. No. Big-O ignores constant factors, so O(k/2) is O(k).
#
# ============================================================
# EDGE CASES
# ============================================================
#
# [1, 2, 3, 4, 5], l = 1, r = 5 -> [5, 4, 3, 2, 1]
# [1, 2, 3, 4, 5], l = 2, r = 4 -> [1, 4, 3, 2, 5]
# [1, 2, 3, 4],    l = 2, r = 3 -> [1, 3, 2, 4]
# [7],              l = 1, r = 1 -> [7]
# [5, 5, 5],        l = 1, r = 3 -> [5, 5, 5]
#
# ============================================================
# REVISION CHECKLIST
# ============================================================
#
# [ ] Check whether the given indexes are 1-based or 0-based.
# [ ] Convert l and r using l - 1 and r - 1.
# [ ] Set low at the start and high at the end of the range.
# [ ] Swap arr[low] and arr[high].
# [ ] Move low forward and high backward.
# [ ] Stop when low >= high.
# [ ] State O(k) time complexity.
# [ ] State O(k) recursive space or O(1) iterative space.
#
# MEMORY TRICK:
# Convert indexes -> Swap both ends -> Move inward -> Repeat.
#
# Practice link:
# https://www.geeksforgeeks.org/problems/reverse-sub-array/0
#
# ============================================================
# TEST CASES
# ============================================================

if __name__ == "__main__":
    recursive = Solution()
    iterative = IterativeSolution()

    test_cases = [
        ([1, 2, 3, 4, 5, 6, 7], 2, 4, [1, 4, 3, 2, 5, 6, 7]),
        ([1, 6, 7, 4], 1, 4, [4, 7, 6, 1]),
        ([1, 2, 3, 4, 5], 2, 4, [1, 4, 3, 2, 5]),
        ([7], 1, 1, [7]),
        ([5, 5, 5], 1, 3, [5, 5, 5]),
    ]

    for original, l, r, expected in test_cases:
        recursive_arr = original.copy()
        iterative_arr = original.copy()
        assert recursive.reverseSubArray(recursive_arr, l, r) == expected
        assert iterative.reverseSubArray(iterative_arr, l, r) == expected

    print("All test cases passed!")

# ============================================================
