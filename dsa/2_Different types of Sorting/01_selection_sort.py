# ============================================================
# 21. SELECTION SORT
# Pattern: Sorting / Repeatedly selecting the minimum element
# ============================================================

# PROBLEM STATEMENT
# Sort the given array in ascending order using Selection Sort.
# Example: [5, 2, 4, 1] -> [1, 2, 4, 5]


# 1. APPROACH
# - Start at position i and assume it contains the minimum.
# - Search the remaining unsorted part using j.
# - Keep the index of the smallest value in min_idx.
# - After searching, swap arr[i] with arr[min_idx].
# - Repeat for the next position.


# 2. VISUAL DIAGRAM
#
# Initial array:
# Index:      0   1   2   3
# Array:     [5,  2,  4,  1]
#             ^           ^
#             i          min
#
# Pass 1: Search [5, 2, 4, 1].
#         2 is smaller than 5 -> min_idx = 1
#         1 is smaller than 2 -> min_idx = 3
#         Swap values at i=0 and min_idx=3.
#
# After pass 1:
#            [1,  2,  4,  5]
#             |-----------|
#              sorted part
#
# Pass 2: Search only [2, 4, 5].
#         Minimum is 2; it is already at the correct position.
#
# After pass 2:
#            [1,  2,  4,  5]
#             |------|
#              sorted part
#
# Pass 3: Search only [4, 5].
#         Minimum is 4; it is already at the correct position.
#
# Final sorted array:
#            [1,  2,  4,  5]
#
# Key idea: the sorted portion grows from left to right,
# one position per pass.


# 3. WHY IT WORKS
# At each pass, the algorithm finds the smallest element in
# the unsorted portion and places it at the first unsorted
# position. Therefore, the sorted portion grows by one each
# pass until the entire array is sorted.


# 4. CORRECT CODE

class Solution:
    def selectionSort(self, arr):
        n = len(arr)

        for i in range(n):
            min_idx = i

            for j in range(i + 1, n):
                if arr[j] < arr[min_idx]:
                    min_idx = j

            arr[i], arr[min_idx] = arr[min_idx], arr[i]

        return arr


# Your submitted logic was correct. The name min_idx is used
# instead of min because min is already a Python built-in.


# 5. DRY RUN
# Input: [5, 2, 4, 1]
#
# Pass 1: i=0, min_idx=0 (value 5)
#   j=1: 2 < 5 -> min_idx=1
#   j=2: 4 < 2 -> no
#   j=3: 1 < 2 -> min_idx=3
#   Swap arr[0] and arr[3] -> [1, 2, 4, 5]
#
# Pass 2: i=1, min_idx=1 (value 2)
#   j=2: 4 < 2 -> no
#   j=3: 5 < 2 -> no
#   Array remains [1, 2, 4, 5]
#
# Pass 3: i=2, min_idx=2 (value 4)
#   j=3: 5 < 4 -> no
#   Array remains [1, 2, 4, 5]
#
# Output: [1, 2, 4, 5]


# 6. COMPLEXITY ANALYSIS
# Best Time:    O(n^2)
# Average Time: O(n^2)
# Worst Time:   O(n^2)
# It still scans the unsorted portion on every pass, even
# when the input is already sorted.
#
# Auxiliary Space: O(1), because sorting happens in place.
# Comparisons: n * (n - 1) / 2
# Stability: Standard Selection Sort is not stable because
# swapping may change the relative order of equal elements.


# 7. INTERVIEW EXPLANATION
# "Selection Sort repeatedly finds the minimum element from
# the unsorted portion and swaps it into the first position
# of that portion. The sorted portion grows by one element
# after each pass. It takes O(n^2) time and O(1) auxiliary
# space."


# 8. COMMON INTERVIEW FOLLOW-UP QUESTIONS
# Q1. Is Selection Sort in-place?
#     Yes, it uses O(1) auxiliary space.
# Q2. Is it stable?
#     No, the standard swapping implementation is not stable.
# Q3. Does an already sorted array improve its time complexity?
#     No. It still performs O(n^2) comparisons.
# Q4. How many swaps can it perform?
#     At most n - 1 swaps when using n - 1 passes.
# Q5. How does it differ from Bubble Sort?
#     Selection Sort selects the minimum and usually swaps
#     once per pass. Bubble Sort swaps adjacent elements.


# 9. EDGE CASES
# Empty:             []
# One element:       [7]
# Already sorted:    [1, 2, 3, 4]
# Reverse sorted:    [4, 3, 2, 1]
# Duplicates:        [3, 1, 3, 2]
# Negative numbers:  [-2, 5, 0, -1]


# 10. REVISION CHECKLIST
# [ ] i is the position where the next minimum belongs.
# [ ] min_idx stores the index of the smallest value found.
# [ ] j searches the remaining unsorted portion.
# [ ] Compare arr[j] with arr[min_idx].
# [ ] Swap after the inner loop finishes.
# [ ] Remember O(n^2) time and O(1) auxiliary space.


# 11. MEMORY TRICK
# "Find the minimum -> Swap it to the front -> Move forward."


# 12. PRACTICE LINK
# GeeksforGeeks:
# https://www.geeksforgeeks.org/problems/selection-sort/1


# 13. TEST CASES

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

    for input_arr, expected in test_cases:
        result = solution.selectionSort(input_arr.copy())
        assert result == expected, (
            f"Failed: input={input_arr}, expected={expected}, got={result}"
        )

    print("All Selection Sort test cases passed!")
