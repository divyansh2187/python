# ============================================================
# 22. OPTIMIZED BUBBLE SORT
# Pattern: Sorting / Adjacent comparisons + Early stopping
# ============================================================

# PROBLEM STATEMENT
# Sort an array in ascending order using Bubble Sort.
#
# Example:
# Input:  [5, 2, 4, 1]
# Output: [1, 2, 4, 5]


# ------------------------------------------------------------
# 1. APPROACH
# ------------------------------------------------------------
# 1. Set j to the last index of the unsorted portion.
# 2. At the start of each pass, set swap = False.
# 3. Compare adjacent elements arr[i] and arr[i + 1].
# 4. If the left element is greater, swap them and set
#    swap = True.
# 5. After the pass, reduce j because the largest remaining
#    element has reached its correct position.
# 6. If swap is still False, no elements were out of order.
#    The array is already sorted, so stop early.


# ------------------------------------------------------------
# 2. VISUAL DIAGRAM
# ------------------------------------------------------------
#
# Input: [5, 2, 4, 1]
#
# PASS 1 (j = 3, swap = False initially)
# Compare 5 and 2 -> swap -> [2, 5, 4, 1], swap = True
# Compare 5 and 4 -> swap -> [2, 4, 5, 1]
# Compare 5 and 1 -> swap -> [2, 4, 1, 5]
# Largest value 5 is now fixed at the right.
#
# PASS 2 (j = 2, reset swap = False)
# Compare 2 and 4 -> no swap
# Compare 4 and 1 -> swap -> [2, 1, 4, 5], swap = True
# Values 4 and 5 are now fixed at the right.
#
# PASS 3 (j = 1, reset swap = False)
# Compare 2 and 1 -> swap -> [1, 2, 4, 5], swap = True
#
# PASS 4 is not needed: j becomes 0, so the loop ends.
#
# EARLY-STOP EXAMPLE:
# Input: [1, 2, 3, 4]
# First pass makes no swaps -> swap remains False.
# The algorithm breaks immediately.
#
# Key idea:
# If a complete pass makes no swaps, the array is sorted.


# ------------------------------------------------------------
# 3. WHY IT WORKS
# ------------------------------------------------------------
# Every adjacent swap moves a larger value toward the right.
# After each complete pass, the largest value in the unsorted
# portion is in its final position.
#
# The swap flag tracks whether the pass changed the array.
# If no swap occurred, every adjacent pair was already in
# ascending order. Therefore, the whole array is sorted and
# further passes are unnecessary.


# ------------------------------------------------------------
# 4. YOUR CURRENT IMPLEMENTATION
# ------------------------------------------------------------

class Solution:
    def bubbleSort(self, arr):
        n = len(arr)
        j = n - 1

        while j > 0:
            swap = False

            for i in range(0, j):
                if arr[i] > arr[i + 1]:
                    arr[i], arr[i + 1] = arr[i + 1], arr[i]
                    swap = True

            j -= 1

            if not swap:
                break

        return arr


# This matches your current approach.
# Python style note: "if not swap" is preferred over
# "if swap == False". Both conditions work the same way.


# ------------------------------------------------------------
# 5. DRY RUN
# ------------------------------------------------------------
# Input: [5, 2, 4, 1]
#
# Start:
# n = 4
# j = 3
#
# PASS 1:
# swap = False
# i = 0: 5 > 2 -> swap -> [2, 5, 4, 1], swap = True
# i = 1: 5 > 4 -> swap -> [2, 4, 5, 1]
# i = 2: 5 > 1 -> swap -> [2, 4, 1, 5]
# j becomes 2. swap is True, so continue.
#
# PASS 2:
# swap = False
# i = 0: 2 > 4 -> no swap
# i = 1: 4 > 1 -> swap -> [2, 1, 4, 5], swap = True
# j becomes 1. swap is True, so continue.
#
# PASS 3:
# swap = False
# i = 0: 2 > 1 -> swap -> [1, 2, 4, 5], swap = True
# j becomes 0. The while loop ends.
#
# Output: [1, 2, 4, 5]


# ------------------------------------------------------------
# 6. COMPLEXITY ANALYSIS
# ------------------------------------------------------------
# Best Time: O(n)
# - If the array is already sorted, the first pass makes
#   no swaps, and the algorithm stops.
#
# Average Time: O(n^2)
# Worst Time: O(n^2)
# - In reverse order, many comparisons and swaps are needed.
#
# Auxiliary Space: O(1)
# - Sorting happens in place; only a few variables are used.
#
# Stability: Stable.
# - Equal elements are not swapped because the condition uses >.


# ------------------------------------------------------------
# 7. INTERVIEW EXPLANATION
# ------------------------------------------------------------
# "I use Bubble Sort with an early-stopping flag. In each
# pass, I compare adjacent elements and swap them if they
# are out of order. The largest unsorted element moves to
# the right after each pass. If a complete pass makes no
# swaps, the array is already sorted, so I stop early.
# The best case is O(n), average and worst cases are O(n^2),
# and auxiliary space is O(1)."


# ------------------------------------------------------------
# 8. COMMON INTERVIEW FOLLOW-UP QUESTIONS
# ------------------------------------------------------------
# Q1. Why initialize swap to False in every pass?
#     Each pass needs to independently track whether it made
#     any swaps.
#
# Q2. Why set swap to True only after an actual swap?
#     It tells us that the current pass changed the array.
#
# Q3. Why can we stop when swap is False?
#     No adjacent pair was out of order, so the array is sorted.
#
# Q4. Why does j decrease?
#     The largest remaining value has reached its final place.
#
# Q5. What is the best-case time complexity?
#     O(n), when the array is already sorted.
#
# Q6. Is this algorithm stable?
#     Yes, because equal values are not swapped.


# ------------------------------------------------------------
# 9. EDGE CASES
# ------------------------------------------------------------
# Empty array:       []
# One element:       [7]
# Already sorted:    [1, 2, 3, 4]
# Reverse sorted:    [4, 3, 2, 1]
# Duplicate values:  [3, 1, 3, 2]
# Negative values:   [-2, 5, 0, -1]


# ------------------------------------------------------------
# 10. REVISION CHECKLIST
# ------------------------------------------------------------
# [ ] Reset swap = False at the beginning of every pass.
# [ ] Compare arr[i] with arr[i + 1].
# [ ] Swap only when arr[i] > arr[i + 1].
# [ ] Set swap = True only when a swap happens.
# [ ] Decrease j after the pass.
# [ ] Break if not swap.
# [ ] Best O(n), average/worst O(n^2), space O(1).


# ------------------------------------------------------------
# 11. MEMORY TRICK
# ------------------------------------------------------------
# "No swap in a full pass = already sorted = stop."


# ------------------------------------------------------------
# 12. PRACTICE LINK
# ------------------------------------------------------------
# GeeksforGeeks:
# https://www.geeksforgeeks.org/problems/bubble-sort/1


# ------------------------------------------------------------
# 13. TEST CASES
# ------------------------------------------------------------

if __name__ == "__main__":
    solution = Solution()

    test_cases = [
        ([], []),
        ([7], [7]),
        ([5, 2, 4, 1], [1, 2, 4, 5]),
        ([1, 2, 3, 4], [1, 2, 3, 4]),
        ([4, 3, 2, 1], [1, 2, 3, 4]),
        ([3, 1, 3, 2], [1, 2, 3, 3]),
        ([-2, 5, 0, -1], [-2, -1, 0, 5]),
    ]

    for values, expected in test_cases:
        result = solution.bubbleSort(values.copy())
        assert result == expected, (
            f"Failed: input={values}, expected={expected}, got={result}"
        )

    print("All optimized Bubble Sort test cases passed!")
