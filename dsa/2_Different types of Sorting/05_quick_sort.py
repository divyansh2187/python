"""
25. QUICK SORT
Pattern: Divide and Conquer + Recursion + Two-Pointer Partition

1. QUESTION IN SIMPLE WORDS
---------------------------
Given an array arr and inclusive indexes low and high, sort that range in
ascending order using Quick Sort.

Example:
    arr = [4, 1, 3, 9, 7], low = 0, high = 4
    Output: [1, 3, 4, 7, 9]

2. CORE IDEA
------------
1. Choose the first element as pivot.
2. Partition the range: move smaller/equal values before the pivot and
   larger values after it.
3. Put the pivot at its final position.
4. Recursively sort the left and right ranges.

This is your first-element-pivot, two-pointer partition variant. It is not
the standard Hoare partition scheme: this version swaps the pivot into its
final position and returns that pivot index.

3. STEP-BY-STEP
---------------
- Set pivot = arr[low], i = low, j = high.
- Move i right while arr[i] <= pivot and i <= high - 1.
- Move j left while arr[j] > pivot and j >= low + 1.
- If i < j, swap arr[i] and arr[j].
- When i and j meet/cross, swap arr[low] with arr[j].
- Return j, the pivot's final index.
- Recursively sort low...j-1 and j+1...high.

4. VISUAL EXAMPLE
-----------------
Input: [7, 3, 8, 2, 5], pivot = 7

Scan i: skips 7 and 3, stops at 8.
Scan j: stops at 5.
Swap 8 and 5:
    [7, 3, 5, 2, 8]

Continue scanning. i and j meet/cross.
Swap pivot 7 with arr[j]:
    [2, 3, 5, 7, 8]

Pivot is now at index 3. Recursively sort the ranges left and right of it.

5. YOUR IMPLEMENTATION
----------------------
"""


class Solution:
    def quickSort(self, arr, low, high):

        def partition(low, high):
            pivot = arr[low]
            i = low
            j = high

            while i < j:
                while i <= high - 1 and arr[i] <= pivot:
                    i += 1

                while j >= low + 1 and arr[j] > pivot:
                    j -= 1

                if i < j:
                    arr[i], arr[j] = arr[j], arr[i]

            arr[low], arr[j] = arr[j], arr[low]
            return j

        def recur(low, high):
            if low < high:
                el = partition(low, high)
                recur(low, el - 1)
                recur(el + 1, high)

        recur(low, high)


"""
6. IMPORTANT LINES EXPLAINED
----------------------------
pivot = arr[low]
    Select the first value in the current range as pivot.

i = low; j = high
    i scans from the left; j scans from the right.

while i <= high - 1 and arr[i] <= pivot
    Move i right past values that belong before the pivot.

while j >= low + 1 and arr[j] > pivot
    Move j left past values that belong after the pivot.

if i < j
    The pointers have not crossed, so swap the misplaced values.

arr[low], arr[j] = arr[j], arr[low]
    Put the pivot into its final position.

return j
    Return the pivot's final index.

if low < high
    Continue only if at least two elements remain. If low == high, one
    element is already sorted. If low > high, the range is empty.

recur(low, el - 1) and recur(el + 1, high)
    Sort both sides, excluding the pivot because it is already positioned.

7. DRY RUN
----------
arr = [7, 3, 8, 2, 5], low = 0, high = 4, pivot = 7

Start: i = 0, j = 4
- i skips 7 and 3, then stops at 8 (index 2).
- j stops at 5 (index 4).
- Swap arr[2] and arr[4]: [7, 3, 5, 2, 8].
- i continues past 5 and 2; j moves left past 8.
- The pointers meet/cross.
- Swap arr[0] and arr[3]: [2, 3, 5, 7, 8].
Pivot's final index = 3.

8. WHY THE BASE CONDITION MATTERS
---------------------------------
low < high means at least two elements need sorting.
low == high means one element: already sorted.
low > high means no elements.
This condition prevents unnecessary partition calls and stops recursion.

9. COMPLEXITY
-------------
Best:    O(n log n)
Average: O(n log n)
Worst:   O(n^2), when partitions are repeatedly very unbalanced.
Auxiliary space: O(log n) average recursion stack; O(n) worst case.
The partition uses in-place swaps. Quick Sort is not stable.

10. INTERVIEW EXPLANATION
-------------------------
"I choose the first element as pivot and scan the range from both ends.
The left pointer skips values less than or equal to the pivot, while the
right pointer skips values greater than the pivot. If both pointers find
misplaced values, I swap them. When they meet or cross, I place the pivot
at its final position and recursively sort the two remaining ranges.
Average time complexity is O(n log n), with O(n^2) worst-case time."

11. COMMON FOLLOW-UP QUESTIONS
------------------------------
Q: Why return j?
A: The pivot is swapped into index j, so j is its final position.

Q: Why recurse on el-1 and el+1?
A: The pivot at el is already sorted and must be excluded.

Q: Is Quick Sort stable?
A: No. Swaps can change the relative order of equal elements.

Q: Is it in-place?
A: Partitioning uses swaps in the original array, but recursion uses stack
   space.

Q: How can worst-case performance be improved?
A: Randomized or median-of-three pivot selection can reduce the chance of
   repeatedly unbalanced partitions.

12. EDGE CASES
--------------
- One element
- Two elements
- Already sorted array
- Reverse sorted array
- All values equal
- Duplicate values
- Negative and positive values

Note: Choosing the first element as pivot can perform poorly on sorted or
duplicate-heavy arrays. This implementation is useful for learning the
partition process; optimized implementations may use better pivot selection
and three-way partitioning.

13. REVISION CHECKLIST
----------------------
[ ] I understand why the first element is the pivot.
[ ] I know what i and j do.
[ ] I can explain both scanning conditions.
[ ] I know when the pointers should swap values.
[ ] I understand why the pivot swaps with arr[j].
[ ] I know why partition returns j.
[ ] I understand if low < high.
[ ] I can explain Quick Sort complexity.

14. MEMORY TRICK
----------------
PICK PIVOT -> SCAN BOTH SIDES -> SWAP WRONG VALUES
-> PLACE PIVOT -> RECURSE LEFT AND RIGHT

15. PRACTICE LINK
-----------------
GeeksforGeeks Quick Sort:
https://www.geeksforgeeks.org/problems/quick-sort/1

16. TEST CASES
--------------
"""

if __name__ == "__main__":
    solution = Solution()
    tests = [
        ([4, 1, 3, 9, 7], [1, 3, 4, 7, 9]),
        ([10, 7, 8, 9, 1, 5], [1, 5, 7, 8, 9, 10]),
        ([5], [5]),
        ([2, 1], [1, 2]),
        ([1, 2, 3, 4, 5], [1, 2, 3, 4, 5]),
        ([5, 4, 3, 2, 1], [1, 2, 3, 4, 5]),
        ([4, 4, 4, 4], [4, 4, 4, 4]),
        ([3, 1, 3, 2, 1], [1, 1, 2, 3, 3]),
        ([-3, 5, 0, -1, 2], [-3, -1, 0, 2, 5]),
        ([7, 3, 8, 2, 5], [2, 3, 5, 7, 8]),
    ]
    for original, expected in tests:
        arr = original.copy()
        solution.quickSort(arr, 0, len(arr) - 1)
        assert arr == expected, f"{original}: expected {expected}, got {arr}"
    print(f"All {len(tests)} test cases passed.")

