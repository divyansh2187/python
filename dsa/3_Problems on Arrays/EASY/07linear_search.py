"""
Problem 01: Linear Search
Pattern: Array Traversal / Linear Search

PROBLEM STATEMENT
-----------------
Given an array of integers `arr` and an integer `x`, find the first
occurrence of `x` in the array.

Return the 0-based index if `x` is present; otherwise, return -1.

EXAMPLES
--------
Example 1:
    arr = [1, 2, 3, 4, 5]
    x = 4
    Output: 3

Example 2:
    arr = [10, 20, 30, 40]
    x = 100
    Output: -1

Example 3:
    arr = [5, 3, 5, 2, 5]
    x = 5
    Output: 0

APPROACH
--------
1. Start at the first element (index 0).
2. Compare each element with x.
3. If an element equals x, return its index immediately.
4. If the loop finishes without finding x, return -1.

WHY IT WORKS
------------
Every array element is checked in order. Therefore, if x exists, the
first matching element is found and its index is returned. If no
element matches, returning -1 correctly indicates that x is absent.

SOLUTION
--------
"""


class Solution:
    def search(self, arr: list[int], x: int) -> int:
        for i in range(len(arr)):
            if arr[i] == x:
                return i
        return -1


"""
DRY RUN
-------
arr = [5, 3, 5, 2, 5], x = 5

i = 0: arr[0] = 5
       5 == x, so return 0.

The function stops at the first occurrence.

COMPLEXITY ANALYSIS
-------------------
Time Complexity:
    Best case:  O(1)  - x is at the first index.
    Worst case: O(n)  - x is at the last index or is absent.
    Average:    O(n)

Space Complexity:
    O(1) - only a constant amount of extra space is used.

INTERVIEW EXPLANATION
--------------------
"I traverse the array from left to right and compare each element with
the target. If I find a match, I return its index. If the traversal
finishes without a match, I return -1. This takes O(n) time in the
worst case and O(1) auxiliary space."

COMMON FOLLOW-UP QUESTIONS
---------------------------
1. What if the array contains duplicate values?
   Return the index of the first occurrence, because the search stops
   at the first match.

2. Can Linear Search work on an unsorted array?
   Yes. The array does not need to be sorted.

3. When is Binary Search preferable?
   When the array is sorted and efficient repeated searching is needed.

EDGE CASES
----------
- Empty array: returns -1.
- Target at the first index: returns 0.
- Target at the last index: returns the last index.
- Target absent: returns -1.
- Duplicate target values: returns the first occurrence.

REVISION CHECKLIST
------------------
[ ] Traverse from index 0 to n - 1.
[ ] Compare arr[i] with x.
[ ] Return i immediately when a match is found.
[ ] Return -1 after the loop if no match exists.

MEMORY TRICK
------------
"Check one by one; return the index when found; otherwise return -1."

PRACTICE
--------
GeeksforGeeks: Search an Element in an Array (Linear Search)
https://www.geeksforgeeks.org/dsa/linear-search/
"""


if __name__ == "__main__":
    solution = Solution()

    assert solution.search([1, 2, 3, 4, 5], 4) == 3
    assert solution.search([10, 20, 30, 40], 100) == -1
    assert solution.search([5, 3, 5, 2, 5], 5) == 0
    assert solution.search([], 7) == -1
    assert solution.search([8], 8) == 0

    print("All test cases passed!")
