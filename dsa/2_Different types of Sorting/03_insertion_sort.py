# ============================================================
# 23. INSERTION SORT
# Pattern: Sorting / Insert each key into the sorted left part
# ============================================================

# PROBLEM STATEMENT
# Sort an array in ascending order using Insertion Sort.
# Example: [5, 3, 4, 1, 2] -> [1, 2, 3, 4, 5]


# 1. APPROACH
# - Treat the first element as the sorted portion.
# - Pick the next element as key.
# - Move left through the sorted portion.
# - Shift every value greater than key one position right.
# - Insert key into the gap.
# - Repeat until the full array is sorted.


# 2. VISUAL DIAGRAM
#
# Start: [5 | 3, 4, 1, 2]
#         sorted | unsorted
#
# Pass 1, key = 3:
# Shift 5 right, insert 3:
#         [3, 5 | 4, 1, 2]
#
# Pass 2, key = 4:
# Shift 5 right, insert 4:
#         [3, 4, 5 | 1, 2]
#
# Pass 3, key = 1:
# Shift 5, 4 and 3 right, insert 1:
#         [1, 3, 4, 5 | 2]
#
# Pass 4, key = 2:
# Shift 5, 4 and 3 right, insert 2:
#         [1, 2, 3, 4, 5]
#
# Final: [1, 2, 3, 4, 5]
#
# The sorted portion grows from left to right.


# 3. WHY IT WORKS
# Before each pass, the portion to the left of i is sorted.
# We save arr[i] as key, shift all larger values right, and
# place key in the gap. This keeps the left portion sorted.
# After the last pass, the entire array is sorted.


# 4. ITERATIVE IMPLEMENTATION

class Solution:
    def insertionSort(self, arr):
        for i in range(1, len(arr)):
            key = arr[i]
            j = i - 1

            while j >= 0 and arr[j] > key:
                arr[j + 1] = arr[j]
                j -= 1

            arr[j + 1] = key

        return arr


# 5. RECURSIVE IMPLEMENTATION
#
# Idea:
# - The first element is already considered sorted.
# - recurr(i) inserts arr[i] into the sorted portion arr[0:i].
# - After inserting the current key, call recurr(i + 1).
# - Stop when i reaches the array length.
#
# Important:
# - Start with recurr(1), not recurr(0), because one element
#   by itself is already sorted.
# - The key must be saved before shifting.
# - Insert key AFTER the while loop, not inside it.

class RecursiveSolution:
    def insertionSort(self, arr):
        n = len(arr)

        def recurr(i):
            # Base case: no elements remain to be inserted.
            if i >= n:
                return

            key = arr[i]
            j = i - 1

            # Shift larger elements one position to the right.
            while j >= 0 and arr[j] > key:
                arr[j + 1] = arr[j]
                j -= 1

            # Insert key into the correct gap.
            arr[j + 1] = key

            # Insert the next element.
            recurr(i + 1)

        recurr(1)
        return arr


# 6. RECURSIVE VISUAL FLOW
#
# Input: [5, 3, 4, 1]
#
# recurr(1): key = 3
# [3, 5, 4, 1]
#       |
#       v
# recurr(2): key = 4
# [3, 4, 5, 1]
#       |
#       v
# recurr(3): key = 1
# [1, 3, 4, 5]
#       |
#       v
# recurr(4): i >= n, STOP
#
# Each recursive call inserts one element into the sorted
# portion, then moves to the next index.


# 7. DRY RUN (ITERATIVE)
# Input: [5, 3, 4, 1]
#
# Pass 1:
# i=1, key=3, j=0
# 5 > 3 -> shift 5 right, j=-1
# Insert 3 at j+1 = 0
# Array: [3, 5, 4, 1]
#
# Pass 2:
# i=2, key=4, j=1
# 5 > 4 -> shift 5 right, j=0
# 3 > 4 -> False; stop
# Insert 4 at j+1 = 1
# Array: [3, 4, 5, 1]
#
# Pass 3:
# i=3, key=1, j=2
# 5 > 1 -> shift, j=1
# 4 > 1 -> shift, j=0
# 3 > 1 -> shift, j=-1
# Insert 1 at index 0
# Array: [1, 3, 4, 5]
#
# Output: [1, 3, 4, 5]


# 8. DRY RUN (RECURSIVE)
# Input: [5, 3, 4, 1]
#
# recurr(1): key=3
# Shift 5; j becomes -1; insert 3 at index 0.
# Array: [3, 5, 4, 1]
#
# recurr(2): key=4
# Shift 5; j becomes 0; insert 4 at index 1.
# Array: [3, 4, 5, 1]
#
# recurr(3): key=1
# Shift 5, 4 and 3; j becomes -1.
# Insert 1 at index 0.
# Array: [1, 3, 4, 5]
#
# recurr(4): i >= n, so recursion stops.
#
# Output: [1, 3, 4, 5]


# 9. COMPLEXITY ANALYSIS
#
# ITERATIVE:
# Best Time: O(n) - already sorted; no shifting is needed.
# Average Time: O(n^2)
# Worst Time: O(n^2) - reverse sorted; maximum shifting.
# Auxiliary Space: O(1) - sorting is done in place.
#
# RECURSIVE:
# Best Time: O(n) - already sorted; each call does O(1) work.
# Average Time: O(n^2)
# Worst Time: O(n^2) - reverse sorted; maximum shifting.
# Auxiliary Space: O(n) - recursive call stack.
#
# Stability: Both versions are stable. The strict > comparison
# does not move equal values past each other.


# 10. INTERVIEW EXPLANATION
#
# Iterative:
# "Insertion Sort builds a sorted portion from left to right.
# For each position, I save the current element as key, shift
# larger elements in the sorted portion one position right,
# and insert key into the gap. It takes O(n) time in the best
# case, O(n^2) in average and worst cases, and O(1) auxiliary
# space. It is stable and in-place."
#
# Recursive:
# "The recursive version inserts one element per function call.
# The first element is already sorted, so recursion starts at
# index 1. Each call shifts larger values, inserts the key,
# and recursively processes the next index. It has O(n^2)
# average/worst time and O(n) recursion-stack space."


# 11. COMMON INTERVIEW FOLLOW-UP QUESTIONS
# Q1. Why save arr[i] in key?
#     Shifting elements could overwrite the original value.
# Q2. Why does j move backwards?
#     We search the sorted portion from right to left.
# Q3. Why use j >= 0?
#     So index 0 is also checked.
# Q4. Why insert at arr[j + 1]?
#     j stops at the last value not greater than key, or
#     becomes -1 if key is the smallest. Thus j+1 is correct.
# Q5. Is Insertion Sort stable?
#     Yes, because equal values are not shifted past each other.
# Q6. When is it useful?
#     For small arrays and nearly sorted arrays.
# Q7. Why does recursive insertion sort start at index 1?
#     The first element alone is already sorted.
# Q8. What is the extra space in the recursive version?
#     O(n) for the recursion call stack.


# 12. EDGE CASES
# Empty:             []
# One element:       [7]
# Already sorted:    [1, 2, 3, 4]
# Reverse sorted:    [4, 3, 2, 1]
# Duplicates:        [3, 1, 3, 2]
# Negative values:   [-2, 5, 0, -1]


# 13. REVISION CHECKLIST
# [ ] Save arr[i] in key before shifting.
# [ ] Start j at i - 1.
# [ ] Continue while j >= 0 and arr[j] > key.
# [ ] Shift larger elements to arr[j + 1].
# [ ] Decrease j after every shift.
# [ ] Insert key at arr[j + 1] after the loop.
# [ ] Recursive version starts with recurr(1).
# [ ] Recursive base case is i >= n.
# [ ] Recursive call recurr(i + 1) happens after insertion.
# [ ] Iterative space O(1); recursive stack space O(n).


# 14. MEMORY TRICK
# "Pick the key -> Shift larger values -> Insert into the gap."
# Recursive memory trick:
# "Insert current key -> Call next index -> Stop at n."


# 15. PRACTICE LINK
# GeeksforGeeks:
# https://www.geeksforgeeks.org/problems/insertion-sort/1


# 16. TEST CASES

if __name__ == "__main__":
    iterative = Solution()
    recursive = RecursiveSolution()

    test_cases = [
        ([], []),
        ([7], [7]),
        ([5, 3, 4, 1], [1, 3, 4, 5]),
        ([1, 2, 3, 4], [1, 2, 3, 4]),
        ([4, 3, 2, 1], [1, 2, 3, 4]),
        ([3, 1, 3, 2], [1, 2, 3, 3]),
        ([-2, 5, 0, -1], [-2, -1, 0, 5]),
        ([2, 2, 2], [2, 2, 2]),
    ]

    for values, expected in test_cases:
        iterative_result = iterative.insertionSort(values.copy())
        recursive_result = recursive.insertionSort(values.copy())

        assert iterative_result == expected, (
            f"Iterative failed: input={values}, "
            f"expected={expected}, got={iterative_result}"
        )
        assert recursive_result == expected, (
            f"Recursive failed: input={values}, "
            f"expected={expected}, got={recursive_result}"
        )

    print("All iterative and recursive Insertion Sort test cases passed!")
