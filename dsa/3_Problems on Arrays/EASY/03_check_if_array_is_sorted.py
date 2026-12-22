# ============================================================
# 28. CHECK IF AN ARRAY IS SORTED
# Pattern: Array Traversal / Adjacent Element Comparison
# ============================================================

# PROBLEM STATEMENT
# Check whether an array is sorted in non-decreasing (ascending)
# order. Equal adjacent values are allowed.
#
# Example:
# [1, 2, 2, 4, 5] -> True
# [1, 3, 2, 4]    -> False


# 1. APPROACH
# - Compare each element with the element immediately after it.
# - If arr[i] > arr[i + 1], the array is not sorted.
# - Return False immediately when a decreasing pair is found.
# - If every adjacent pair is valid, return True.


# 2. IMPORTANT: UNDERSTANDING len(), INDEXES, AND range()
#
# Example:
# arr = [10, 20, 30, 40]
#
# len(arr)     = 4  -> number of elements
# len(arr) - 1 = 3  -> last valid index
# len(arr) - 2 = 2  -> second-last index
#
# Python range() EXCLUDES its stop value:
#
# range(3) generates: 0, 1, 2
# It does NOT generate 3.
#
# Therefore:
# range(len(arr) - 1)
# becomes range(3), which generates i = 0, 1, 2.
#
# Comparisons:
# i=0 -> arr[0] with arr[1] -> 10 with 20
# i=1 -> arr[1] with arr[2] -> 20 with 30
# i=2 -> arr[2] with arr[3] -> 30 with 40
#
# There is NO i=3, so arr[4] is never accessed.
#
# Why not range(len(arr) - 2)?
# It becomes range(2), which generates only 0, 1.
# It checks:
# i=0 -> arr[0] with arr[1]
# i=1 -> arr[1] with arr[2]
# It misses the final pair: arr[2] with arr[3].
#
# Key rule:
# When accessing arr[i + 1], the largest safe i is len(arr)-2.
# But range() needs a STOP value one greater than that maximum i.
# Therefore the correct stop value is len(arr)-1.


# 3. VISUAL DIAGRAM
#
# Index:  0    1    2    3
# Array: [10,  20,  30,  40]
#          |----|
#               |----|
#                    |----|
#
# Every adjacent pair is checked exactly once.
# No comparison is needed after the final element because it
# has no next element.


# 4. CORRECT IMPLEMENTATION

class Solution:
    def isSorted(self, arr):
        for i in range(len(arr) - 1):
            if arr[i] > arr[i + 1]:
                return False

        return True


# 5. DRY RUN: SORTED ARRAY
# Input: [1, 2, 2, 4, 5]
#
# len(arr) = 5
# range(len(arr)-1) = range(4) -> i = 0, 1, 2, 3
#
# i=0: 1 > 2? False
# i=1: 2 > 2? False
# i=2: 2 > 4? False
# i=3: 4 > 5? False
#
# No decreasing pair found -> return True.


# 6. DRY RUN: NOT SORTED
# Input: [1, 3, 2, 4]
#
# i=0: 1 > 3? False
# i=1: 3 > 2? True
#
# Return False immediately. No need to check further.


# 7. WHY IT WORKS
# An array is sorted in non-decreasing order exactly when every
# adjacent pair satisfies arr[i] <= arr[i + 1].
# If any pair violates this condition, the array is not sorted.
# If all pairs pass, the entire array is sorted.


# 8. COMPLEXITY ANALYSIS
# Best Time: O(1) - first adjacent pair is out of order.
# Worst Time: O(n) - all pairs are checked.
# Auxiliary Space: O(1) - no extra data structure is used.


# 9. INTERVIEW EXPLANATION
# "I traverse the array and compare every element with its next
# element. If the current element is greater than the next one,
# I return False. If the loop finishes without finding a
# violation, I return True. The worst-case time complexity is
# O(n), and auxiliary space complexity is O(1)."


# 10. COMMON INTERVIEW FOLLOW-UP QUESTIONS
# Q1. Why use range(len(arr) - 1)?
#     Because we access arr[i+1]. The final i must be the
#     second-last index, and range excludes its stop value.
#
# Q2. Why not range(len(arr) - 2)?
#     It stops one comparison too early and misses the final pair.
#
# Q3. Why use > instead of >=?
#     Non-decreasing order allows equal adjacent values.
#
# Q4. What if the array is empty or has one element?
#     The loop does not run, so the function returns True.
#
# Q5. Can we stop early?
#     Yes. Return False as soon as an out-of-order pair is found.


# 11. EDGE CASES
# Empty:             []           -> True
# One element:       [7]          -> True
# Two sorted:        [1, 2]       -> True
# Two unsorted:      [2, 1]       -> False
# Duplicates:        [1, 2, 2]    -> True
# Reverse sorted:    [4, 3, 2]    -> False
# Unsorted at end:   [1, 2, 3, 0] -> False
# Negative values:   [-5, -2, 0]  -> True


# 12. REVISION CHECKLIST
# [ ] Compare arr[i] with arr[i + 1].
# [ ] Use range(len(arr) - 1).
# [ ] If arr[i] > arr[i + 1], return False.
# [ ] Return True after the loop.
# [ ] Remember: range stop value is excluded.
# [ ] Time O(n), auxiliary space O(1).


# 13. MEMORY TRICK
# "Need i+1? Stop range at len(arr)-1."


# 14. PRACTICE LINK
# GeeksforGeeks:
# https://www.geeksforgeeks.org/problems/check-if-an-array-is-sorted0701/1


# 15. TEST CASES

if __name__ == "__main__":
    solution = Solution()

    test_cases = [
        ([], True),
        ([7], True),
        ([1, 2], True),
        ([2, 1], False),
        ([1, 2, 2, 4, 5], True),
        ([1, 3, 2, 4], False),
        ([4, 3, 2, 1], False),
        ([1, 2, 3, 0], False),
        ([-5, -2, 0, 3], True),
        ([3, 3, 3], True),
    ]

    for values, expected in test_cases:
        result = solution.isSorted(values.copy())
        assert result == expected, (
            f"Failed: input={values}, expected={expected}, got={result}"
        )

    print("All Check If Array Is Sorted test cases passed!")
