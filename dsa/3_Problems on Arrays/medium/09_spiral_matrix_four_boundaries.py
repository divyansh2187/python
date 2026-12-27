"""
34. SPIRAL MATRIX
Pattern: Matrix | Four Boundaries | Simulation

PROBLEM
Given an m x n matrix, return all elements in clockwise spiral order.

Example:
Input:
    [[1, 2, 3, 4],
     [5, 6, 7, 8],
     [9, 10, 11, 12]]

Output:
    [1, 2, 3, 4, 8, 12, 11, 10, 9, 5, 6, 7]

APPROACH: FOUR BOUNDARIES
Maintain four boundaries:
- top: first unvisited row
- bottom: last unvisited row
- left: first unvisited column
- right: last unvisited column

Traverse clockwise:
1. Top row: left to right; then top += 1.
2. Right column: top to bottom; then right -= 1.
3. Bottom row: right to left, if top <= bottom; then bottom -= 1.
4. Left column: bottom to top, if left <= right; then left += 1.

Repeat while top <= bottom and left <= right.

CODE
----
"""

class Solution:
    def spiralOrder(self, matrix: list[list[int]]) -> list[int]:
        if not matrix or not matrix[0]:
            return []

        row = len(matrix)
        col = len(matrix[0])

        top = 0
        left = 0
        right = col - 1
        bottom = row - 1
        result = []

        while top <= bottom and left <= right:
            for i in range(left, right + 1):
                result.append(matrix[top][i])
            top += 1

            for i in range(top, bottom + 1):
                result.append(matrix[i][right])
            right -= 1

            if top <= bottom:
                for i in range(right, left - 1, -1):
                    result.append(matrix[bottom][i])
                bottom -= 1

            if left <= right:
                for i in range(bottom, top - 1, -1):
                    result.append(matrix[i][left])
                left += 1

        return result


"""
VISUAL EXPLANATION
------------------
Input:
    1  2  3  4
    5  6  7  8
    9 10 11 12

Clockwise order:
    1 -> 2 -> 3 -> 4
                       |
    5 <- 6 <- 7 <- 8  12
    |                 ^
    9 -> 10 -> 11 ----

Result:
    [1, 2, 3, 4, 8, 12, 11, 10, 9, 5, 6, 7]

WHY IT WORKS
------------
The four boundaries define the remaining unvisited rectangle. Each
traversal visits one edge and moves that edge's boundary inward.
The outer while condition stops when no rows or columns remain.

The two inner conditions prevent duplicates:
- top <= bottom means a bottom row still exists.
- left <= right means a left column still exists.

DRY RUN
-------
Input:
    [[1, 2, 3, 4],
     [5, 6, 7, 8],
     [9, 10, 11, 12]]

Initial:
    top=0, bottom=2, left=0, right=3

First round:
- Top row: 1, 2, 3, 4. Then top=1.
- Right column: 8, 12. Then right=2.
- Bottom row: 11, 10, 9. Then bottom=1.
- Left column: 5. Then left=1.

Result so far:
    [1, 2, 3, 4, 8, 12, 11, 10, 9, 5]

Remaining boundaries:
    top=1, bottom=1, left=1, right=2

Next:
- Top row: 6, 7. Then top=2.
- No bottom row remains, so top <= bottom is false.
- No left column remains, so left <= right is false.

Final:
    [1, 2, 3, 4, 8, 12, 11, 10, 9, 5, 6, 7]

RANGE() REMINDER
----------------
Python range(start, stop, step) excludes stop.
- range(left, right + 1) includes right.
- range(right, left - 1, -1) includes left while moving backwards.
- range(bottom, top - 1, -1) includes top while moving upwards.

COMPLEXITY ANALYSIS
-------------------
Let m = number of rows and n = number of columns.

Time: O(m*n)
Every element is appended exactly once, so all m*n elements are
processed once.

Auxiliary space: O(1)
Only boundary variables and loop variables are used.

Output space: O(m*n)
The result list stores all m*n elements. Output space is not counted
as auxiliary space.

INTERVIEW EXPLANATION
---------------------
"I use four boundaries: top, bottom, left, and right. I traverse the
top row, right column, bottom row, and left column in clockwise order.
After each traversal, I move the corresponding boundary inward.
Before traversing the bottom row and left column, I check that those
boundaries still exist to avoid duplicate elements. Every element is
visited once, so the time complexity is O(m*n), with O(1) auxiliary
space excluding the output."

COMMON FOLLOW-UP QUESTIONS
--------------------------
1. Why use four boundaries?
   They define the unvisited rectangular portion of the matrix.

2. Why is the outer condition
       while top <= bottom and left <= right
   used?
   It ensures at least one row and one column remain.

3. Why check top <= bottom before the bottom row?
   The top traversal may have consumed the final remaining row.

4. Why check left <= right before the left column?
   The right traversal may have consumed the final remaining column.

5. Why use left - 1 in range(right, left - 1, -1)?
   The stop value is exclusive; left - 1 makes left included.

6. Does it work for rectangular matrices?
   Yes. Rows and columns are tracked separately.

EDGE CASES
----------
- Empty matrix: returns [].
- One row: traverses left to right.
- One column: traverses top to bottom.
- 1 x 1 matrix: returns its only element.
- Wide or tall rectangular matrix: works correctly.

REVISION CHECKLIST
------------------
[ ] Initialize top=0 and left=0.
[ ] Initialize right=col-1 and bottom=row-1.
[ ] Traverse top, then increment top.
[ ] Traverse right, then decrement right.
[ ] Check top <= bottom before traversing bottom.
[ ] Traverse bottom backwards, then decrement bottom.
[ ] Check left <= right before traversing left.
[ ] Traverse left upwards, then increment left.
[ ] Remember O(m*n) time and O(1) auxiliary space.

MEMORY TRICK
------------
Traversal: TOP -> RIGHT -> BOTTOM -> LEFT.
Boundary movement: top down, right left, bottom up, left right.

PRACTICE LINK
-------------
https://leetcode.com/problems/spiral-matrix/

TEST CASES
----------
"""

def _run_tests():
    solution = Solution()
    tests = [
        ([], []),
        ([[]], []),
        ([[1]], [1]),
        ([[1, 2, 3, 4]], [1, 2, 3, 4]),
        ([[1], [2], [3], [4]], [1, 2, 3, 4]),
        ([[1, 2], [3, 4]], [1, 2, 4, 3]),
        ([[1, 2, 3], [4, 5, 6], [7, 8, 9]],
         [1, 2, 3, 6, 9, 8, 7, 4, 5]),
        ([[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12]],
         [1, 2, 3, 4, 8, 12, 11, 10, 9, 5, 6, 7]),
        ([[1, 2], [3, 4], [5, 6]], [1, 2, 4, 6, 5, 3]),
        ([[1, 2, 3], [4, 5, 6]], [1, 2, 3, 6, 5, 4]),
    ]

    for number, (matrix, expected) in enumerate(tests, 1):
        actual = solution.spiralOrder(matrix)
        assert actual == expected, (
            f"Test {number} failed: expected {expected}, got {actual}"
        )

    print(f"All {len(tests)} tests passed.")


if __name__ == "__main__":
    _run_tests()
