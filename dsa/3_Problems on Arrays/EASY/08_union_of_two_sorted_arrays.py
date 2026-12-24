"""
29. UNION OF TWO SORTED ARRAYS
Pattern: Two Pointers + Merge Technique

Problem:
Given two sorted arrays that may contain duplicates, return their union:
all distinct values in sorted order.

Example:
a = [1, 2, 2, 3, 5]
b = [2, 3, 4, 5, 6]
Output = [1, 2, 3, 4, 5, 6]

APPROACH
--------
Use two pointers:
- i tracks the current element in a.
- j tracks the current element in b.

Compare a[i] and b[j]:
1. If equal, add the value once and move both pointers.
2. If a[i] is greater, add b[j] and move j.
3. Otherwise, add a[i] and move i.

When one array finishes, process the remaining elements of the other array.

The add() helper prevents duplicates:
    if not result or result[-1] != value:
        result.append(value)

- not result is True when the list is empty.
- result[-1] means the last element.
- If the last element differs from value, append value.
Because the output is sorted, duplicates are adjacent.


VISUAL WALKTHROUGH
------------------
a = [1, 2, 2, 3, 5]
     ^
     i

b = [2, 3, 4, 5, 6]
     ^
     j

Compare 1 and 2 -> add 1; move i.
Compare 2 and 2 -> add 2 once; move both.
Compare 2 and 3 -> skip duplicate 2; move i.
Compare 3 and 3 -> add 3 once; move both.
Compare 5 and 4 -> add 4; move j.
Compare 5 and 5 -> add 5 once; move both.
a is finished -> add remaining 6.

Final result: [1, 2, 3, 4, 5, 6]


CORRECT IMPLEMENTATION
----------------------
"""


class Solution:
    def findUnion(self, a: list[int], b: list[int]) -> list[int]:
        result = []
        i = 0
        j = 0

        def add(value):
            if not result or result[-1] != value:
                result.append(value)

        while i < len(a) and j < len(b):
            if a[i] == b[j]:
                add(a[i])
                i += 1
                j += 1
            elif a[i] > b[j]:
                add(b[j])
                j += 1
            else:
                add(a[i])
                i += 1

        while i < len(a):
            add(a[i])
            i += 1

        while j < len(b):
            add(b[j])
            j += 1

        return result


"""
WHY IT WORKS
------------
Both arrays are sorted. Therefore, the smaller current value is the next
value in the union. Equal values are added once and both pointers advance.
The helper skips duplicates already at the end of the result.

DRY RUN
-------
a = [1, 2, 2, 3, 5]
b = [2, 3, 4, 5, 6]

Step | Compared | Action                  | result
-----|----------|-------------------------|----------------
  1  | 1, 2     | Add 1; move i           | [1]
  2  | 2, 2     | Add 2; move both        | [1, 2]
  3  | 2, 3     | Skip duplicate 2; move i| [1, 2]
  4  | 3, 3     | Add 3; move both        | [1, 2, 3]
  5  | 5, 4     | Add 4; move j           | [1, 2, 3, 4]
  6  | 5, 5     | Add 5; move both        | [1, 2, 3, 4, 5]
  7  | done, 6  | Add remaining 6         | [1, 2, 3, 4, 5, 6]


COMPLEXITY
----------
Let n = len(a), m = len(b).
- Time: O(n + m), because each pointer moves forward at most once per element.
- Auxiliary space: O(1), excluding the output list.
- Output space: O(n + m) in the worst case.


INTERVIEW EXPLANATION
---------------------
"Both arrays are sorted, so I use two pointers to merge them in increasing
order. I append the smaller current value. If the values are equal, I append
it once and advance both pointers. A helper function prevents duplicates.
Finally, I process any remaining elements. The time complexity is O(n + m)."


COMMON FOLLOW-UP QUESTIONS
--------------------------
1. Why use two pointers instead of a set?
   The arrays are already sorted, so two pointers achieve O(n + m) time
   without sorting the combined values.

2. Why check result[-1]?
   Values are added in sorted order, so duplicates are adjacent. Checking
   the last output value is sufficient.

3. Why move both pointers when values are equal?
   The value occurs in both arrays. Adding it once and advancing both pointers
   avoids processing that shared value again.

4. What if one array is empty?
   The main loop is skipped; the remaining loop processes the non-empty array.


EDGE CASES
----------
- Both arrays empty.
- One array empty.
- Identical arrays.
- Duplicate values inside either array.
- No common values.
- Negative values.
- One-element arrays.


REVISION CHECKLIST
------------------
[ ] Initialize i = 0 and j = 0.
[ ] Continue while both pointers are in range.
[ ] Compare a[i] and b[j].
[ ] Move the pointer for the smaller value.
[ ] Move both pointers when values are equal.
[ ] Use add() to avoid duplicates.
[ ] Process remaining elements.
[ ] Return result.


MEMORY TRICK
------------
"Choose the smaller value; if equal, move both; add() removes duplicates."


PRACTICE
--------
https://www.geeksforgeeks.org/problems/union-of-two-sorted-arrays/1


TEST CASES
----------
"""
if __name__ == "__main__":
    solver = Solution()
    tests = [
        ([1, 2, 2, 3, 5], [2, 3, 4, 5, 6], [1, 2, 3, 4, 5, 6]),
        ([], [], []),
        ([1, 2, 3], [], [1, 2, 3]),
        ([], [1, 1, 2, 3], [1, 2, 3]),
        ([1, 1, 1], [1, 1], [1]),
        ([1, 3, 5], [2, 4, 6], [1, 2, 3, 4, 5, 6]),
        ([-5, -2, 0], [-3, -2, 4], [-5, -3, -2, 0, 4]),
        ([1], [1], [1]),
        ([1, 2, 3], [1, 2, 3], [1, 2, 3]),
        ([1, 2, 2, 2, 7], [2, 2, 4, 7, 7], [1, 2, 4, 7]),
    ]

    for number, (a, b, expected) in enumerate(tests, start=1):
        actual = solver.findUnion(a, b)
        assert actual == expected, (
            f"Test {number}: expected {expected}, got {actual}"
        )

    print(f"All {len(tests)} test cases passed.")
