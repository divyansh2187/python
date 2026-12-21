"""
24. MERGE SORT
Pattern: Divide and Conquer + Recursion + Two-Pointer Merge

1. QUESTION EXPLAINED IN SIMPLE WORDS
------------------------------------
You are given an array arr and two indexes:
- l = starting index
- r = ending index (INCLUSIVE)

Sort only the elements from l through r in ascending order using Merge Sort.
The original array must be updated. Elements outside this range stay unchanged.

Example 1:
    arr = [4, 1, 3, 9, 7], l = 0, r = 4
    Output: [1, 3, 4, 7, 9]

Example 2:
    arr = [10, 9, 8, 7, 6, 5, 4, 3, 2, 1], l = 0, r = 9
    Output: [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

Example 3 (partial range):
    arr = [90, 50, 30, 10, 80, 70], l = 1, r = 3
    Only [50, 30, 10] is sorted.
    Final array: [90, 10, 30, 50, 80, 70]

2. CORE IDEA
------------
Merge Sort has two stages:
A. DIVIDE: Split the array into halves until each part has one element.
B. MERGE: Combine two sorted halves into one sorted list.

A one-element list is already sorted. This is the recursion base case.

3. STEP-BY-STEP APPROACH
------------------------
1. Select the requested portion using arr[l:r + 1].
2. recurr() recursively divides that portion into left and right halves.
3. When a list has zero or one element, return it.
4. Recursively sort both halves.
5. short() merges the two sorted halves using pointers i and j.
6. Append whichever value is smaller, then move that pointer.
7. Append any values left over in either half.
8. Put the sorted result back into arr[l:r + 1], then return arr.

Important Python detail:
Python slicing excludes its ending index. The problem's r is inclusive,
so arr[l:r + 1] includes index r.

4. VISUAL EXAMPLE
-----------------
Input: [4, 1, 3, 9, 7]

DIVIDE:
              [4, 1, 3, 9, 7]
               /           \\
           [4, 1]         [3, 9, 7]
           /   \\           /    \\
         [4]   [1]       [3]   [9, 7]
                               /   \\
                             [9]   [7]

MERGE:
    [4] + [1]       -> [1, 4]
    [9] + [7]       -> [7, 9]
    [3] + [7, 9]    -> [3, 7, 9]
    [1, 4] + [3, 7, 9] -> [1, 3, 4, 7, 9]

5. YOUR CORRECT IMPLEMENTATION
------------------------------
The implementation below preserves your helper names and your approach.
It updates the requested range in the original array.
"""


class Solution:
    def mergeSort(self, arr, l, r):

        def short(left, right):
            i = 0
            j = 0
            n = len(left)
            m = len(right)

            result = []

            while i < n and j < m:
                if left[i] <= right[j]:
                    result.append(left[i])
                    i += 1
                else:
                    result.append(right[j])
                    j += 1

            if i < n:
                for i in range(i, n):
                    result.append(left[i])

            if j < m:
                for j in range(j, m):
                    result.append(right[j])

            return result

        def recurr(arr):
            if len(arr) <= 1:
                return arr

            mid = len(arr) // 2

            left = recurr(arr[:mid])
            right = recurr(arr[mid:])

            return short(left, right)

        arr[l:r + 1] = recurr(arr[l:r + 1])
        return arr


"""
6. IMPORTANT LINES EXPLAINED
----------------------------
short(left, right):
    Receives two already-sorted lists and combines them into one sorted list.

i and j:
    i tracks the current element in left; j tracks the current element in right.

while i < n and j < m:
    Compare values while both lists still have unprocessed elements.

if left[i] <= right[j]:
    Append the smaller value from left. The <= also preserves stability:
    equal values from the left half are selected first.

if i < n / if j < m:
    One list may finish first. Append all remaining elements from the other.

if len(arr) <= 1:
    Base case. Empty and one-element lists are already sorted.

mid = len(arr) // 2:
    Finds the middle position.

left = recurr(arr[:mid])
right = recurr(arr[mid:]):
    Recursively sorts both halves.

return short(left, right):
    Merges the sorted halves.

arr[l:r + 1] = recurr(arr[l:r + 1]):
    1. Selects the requested range.
    2. Recursion returns that range sorted.
    3. Slice assignment replaces the original range with the sorted values.

return arr:
    Returns the updated original array.

7. DRY RUN OF short()
---------------------
left = [1, 4]
right = [3, 7, 9]

Start: i = 0, j = 0, result = []

Compare 1 and 3 -> append 1 -> result [1], i = 1
Compare 4 and 3 -> append 3 -> result [1, 3], j = 1
Compare 4 and 7 -> append 4 -> result [1, 3, 4], i = 2

left is finished. Append remaining right values [7, 9].
Final result: [1, 3, 4, 7, 9]

8. WHY IT WORKS
---------------
- Every one-element part is already sorted.
- Each merge receives two sorted lists.
- Selecting the smaller front value repeatedly builds a sorted result.
- Appending leftovers ensures no values are lost.
- Repeating this process produces a sorted requested range.

9. COMPLEXITY ANALYSIS
----------------------
Best time:    O(n log n)
Average time: O(n log n)
Worst time:   O(n log n)

Reason:
There are O(log n) levels of splitting. At each level, merging processes
O(n) elements. Therefore total time is O(n log n).

Auxiliary space: O(n), for temporary lists created during merging/recursion.
Stable: Yes, because the comparison uses <=.
In-place: No, not in the strict algorithmic sense; this implementation uses
          additional temporary memory.

10. INTERVIEW EXPLANATION
-------------------------
"I use divide and conquer. I recursively divide the array into two halves
until each subarray has at most one element. Then I merge the sorted halves
using two pointers, repeatedly appending the smaller current element and
finally appending any leftovers. I put the sorted result back into the
requested range. The time complexity is O(n log n), and auxiliary space is
O(n)."

11. COMMON FOLLOW-UP QUESTIONS
------------------------------
Q: Why is len(arr) <= 1 the base case?
A: An empty or one-element list is already sorted, so recursion can stop.

Q: Why O(n log n)?
A: There are log n split levels, and each level processes n elements overall.

Q: Is Merge Sort stable?
A: Yes. Using <= chooses from the left half first when values are equal.

Q: Is it in-place?
A: No. This implementation creates temporary lists and uses O(n) extra space.

Q: Why arr[l:r + 1]?
A: Python excludes the slice's ending index, but r is inclusive in this task.

Q: Does it handle duplicates?
A: Yes. It retains every occurrence and sorts them.

12. EDGE CASES
--------------
- One element: [5]
- Two elements: [2, 1]
- Already sorted input
- Reverse sorted input
- All values equal
- Duplicate values
- Sorting only a middle portion of the array

13. REVISION CHECKLIST
----------------------
[ ] I can explain divide and conquer.
[ ] I know why one element is the base case.
[ ] I can explain the two pointers in short().
[ ] I remember to append leftover values.
[ ] I understand arr[l:r + 1].
[ ] I can explain O(n log n) time and O(n) auxiliary space.

14. MEMORY TRICK
----------------
DIVIDE -> SORT LEFT -> SORT RIGHT -> MERGE -> PUT BACK

For merging:
COMPARE -> APPEND SMALLER -> MOVE POINTER -> APPEND LEFTOVERS

15. PRACTICE LINK
-----------------
GeeksforGeeks - Merge Sort:
https://www.geeksforgeeks.org/problems/merge-sort/1

16. TEST CASES
--------------
"""


if __name__ == "__main__":
    solution = Solution()
    tests = [
        ([4, 1, 3, 9, 7], 0, 4, [1, 3, 4, 7, 9]),
        ([10, 9, 8, 7, 6, 5, 4, 3, 2, 1], 0, 9,
         [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]),
        ([5], 0, 0, [5]),
        ([2, 1], 0, 1, [1, 2]),
        ([4, 4, 4, 4], 0, 3, [4, 4, 4, 4]),
        ([3, 1, 3, 2, 1], 0, 4, [1, 1, 2, 3, 3]),
        ([90, 50, 30, 10, 80, 70], 1, 3, [90, 10, 30, 50, 80, 70]),
        ([8, 7, 6, 5, 4], 1, 3, [8, 5, 6, 7, 4]),
    ]

    for original, l, r, expected in tests:
        actual = solution.mergeSort(original.copy(), l, r)
        assert actual == expected, (
            f"Failed for {original}, l={l}, r={r}: "
            f"expected {expected}, got {actual}"
        )

    print(f"All {len(tests)} test cases passed.")
