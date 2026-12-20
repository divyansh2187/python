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


# 4. YOUR FINAL CORRECT IMPLEMENTATION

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


# 5. DRY RUN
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


# 6. COMPLEXITY ANALYSIS
# Best Time: O(n) - already sorted; no shifting is needed.
# Average Time: O(n^2)
# Worst Time: O(n^2) - reverse sorted; maximum shifting.
# Auxiliary Space: O(1) - sorting is done in place.
# Stability: Stable. The strict > comparison does not move
# equal values past each other.


# 7. INTERVIEW EXPLANATION
# "Insertion Sort builds a sorted portion from left to right.
# For each position, I save the current element as key, shift
# larger elements in the sorted portion one position right,
# and insert key into the gap. It takes O(n) time in the best
# case, O(n^2) in average and worst cases, and O(1) auxiliary
# space. It is stable and in-place."


# 8. COMMON INTERVIEW FOLLOW-UP QUESTIONS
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


# 9. EDGE CASES
# Empty:             []
# One element:       [7]
# Already sorted:    [1, 2, 3, 4]
# Reverse sorted:    [4, 3, 2, 1]
# Duplicates:        [3, 1, 3, 2]
# Negative values:   [-2, 5, 0, -1]


# 10. REVISION CHECKLIST
# [ ] Save arr[i] in key before shifting.
# [ ] Start j at i - 1.
# [ ] Continue while j >= 0 and arr[j] > key.
# [ ] Shift larger elements to arr[j + 1].
# [ ] Decrease j after every shift.
# [ ] Insert key at arr[j + 1] after the loop.
# [ ] Best O(n), average/worst O(n^2), space O(1).


# 11. MEMORY TRICK
# "Pick the key -> Shift larger values -> Insert into the gap."


# 12. PRACTICE LINK
# GeeksforGeeks:
# https://www.geeksforgeeks.org/problems/insertion-sort/1


# 13. TEST CASES

if __name__ == "__main__":
    solution = Solution()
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
        result = solution.insertionSort(values.copy())
        assert result == expected, (
            f"Failed: input={values}, expected={expected}, got={result}"
        )

    print("All Insertion Sort test cases passed!")
