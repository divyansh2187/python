"""
32. SET MATRIX ZEROES — LEETCODE 73
Patterns: Matrix Traversal, Row/Column Marking

This file contains ONLY Approach 1 and Approach 2.

===============================================================================
1. PROBLEM STATEMENT
===============================================================================
If a matrix cell is 0, set its entire row and column to 0. Modify in-place.

Example:
Input:
    [[1, 1, 1],
     [1, 0, 1],
     [1, 1, 1]]

Output:
    [[1, 0, 1],
     [0, 0, 0],
     [1, 0, 1]]

Important: Only original zeroes determine which rows and columns are zeroed.
Newly created zeroes must not trigger additional changes.

===============================================================================
2. APPROACH 1 — TEMPORARY -inf MARKER (YOUR FIRST APPROACH)
===============================================================================
Idea:
1. Find each original zero.
2. Mark its row and column with float("-inf"), without overwriting zeroes.
3. After scanning, convert all -inf markers to 0.

Your corrected implementation:

    class Solution:
        def markinfinit(self, row, col, matrix):
            r = len(matrix)
            c = len(matrix[0])

            for i in range(r):
                if matrix[i][col] != 0:
                    matrix[i][col] = float("-inf")

            for j in range(c):
                if matrix[row][j] != 0:
                    matrix[row][j] = float("-inf")

        def setZeroes(self, matrix):
            r = len(matrix)
            c = len(matrix[0])

            for i in range(r):
                for j in range(c):
                    if matrix[i][j] == 0:
                        self.markinfinit(i, j, matrix)

            for i in range(r):
                for j in range(c):
                    if matrix[i][j] == float("-inf"):
                        matrix[i][j] = 0

Visual explanation:

Original matrix:
       c0   c1   c2
r0     1    2    3
r1     4    0    6
r2     7    8    9

Original zero is at (r1, c1). Mark its row and column:

       c0    c1    c2
r0     1    -inf   3
r1    -inf    0   -inf
r2     7    -inf   9

Convert -inf to zero:

       c0   c1   c2
r0     1    0    3
r1     0    0    0
r2     7    0    9

Why it works:
The scan checks matrix[i][j] == 0. Marked cells contain -inf, so they are
not mistaken for original zeroes.

Complexity:
Let m = rows, n = columns, z = number of original zeroes.
Time: O(m*n + z*(m+n)); worst case O(m*n*(m+n)).
Auxiliary space: O(1).

Limitation:
This assumes -inf is not a valid input value. It is safe for LeetCode 73,
where matrix elements are integers.

===============================================================================
3. APPROACH 2 — ROW AND COLUMN TRACKING ARRAYS (YOUR SECOND APPROACH)
===============================================================================
Idea:
Use two arrays to remember which rows and columns contain original zeroes.

row_track[i] = -1 means row i must become zero.
col_track[j] = -1 means column j must become zero.

Your corrected implementation:

    class Solution:
        def setZeroes(self, matrix: list[list[int]]) -> None:
            r = len(matrix)
            c = len(matrix[0])

            col_track = [0] * c
            row_track = [0] * r

            for i in range(r):
                for j in range(c):
                    if matrix[i][j] == 0:
                        col_track[j] = -1
                        row_track[i] = -1

            for i in range(r):
                for j in range(c):
                    if col_track[j] == -1 or row_track[i] == -1:
                        matrix[i][j] = 0

Visual explanation:

Original matrix (3 rows x 4 columns):
       c0   c1   c2   c3
r0      1    2    3    4
r1      5    0    7    8
r2      9   10   11   12

Original zero is at row 1, column 1.

After first traversal:
    row_track = [0, -1, 0]       # one slot per row
    col_track = [0, -1, 0, 0]    # one slot per column

During second traversal, set a cell to zero if:
    row_track[i] == -1 OR col_track[j] == -1

Result:
       c0   c1   c2   c3
r0      1    0    3    4
r1      0    0    0    0
r2      9    0   11   12

Why the tracking arrays have these sizes:
r = len(matrix)       # number of rows
c = len(matrix[0])    # number of columns
row_track = [0] * r   # one marker per row
col_track = [0] * c   # one marker per column

Why it works:
The first traversal records all affected rows and columns without modifying
the matrix. The second traversal applies the changes. Newly created zeroes
cannot affect the recording pass.

Complexity:
Time: O(m*n) — two complete traversals.
Auxiliary space: O(m+n) — row and column tracking arrays.

===============================================================================
4. DRY RUN — APPROACH 2
===============================================================================
Input:
    [[1, 2, 3],
     [4, 0, 6],
     [7, 8, 9]]

Initially:
    row_track = [0, 0, 0]
    col_track = [0, 0, 0]

At matrix[1][1] == 0:
    row_track[1] = -1
    col_track[1] = -1

After first traversal:
    row_track = [0, -1, 0]
    col_track = [0, -1, 0]

Second traversal:
    (0,0): no marker -> keep 1
    (0,1): column 1 marked -> 0
    (0,2): no marker -> keep 3
    (1,0): row 1 marked -> 0
    (1,1): row and column marked -> 0
    (1,2): row 1 marked -> 0
    (2,0): no marker -> keep 7
    (2,1): column 1 marked -> 0
    (2,2): no marker -> keep 9

Output:
    [[1, 0, 3],
     [0, 0, 0],
     [7, 0, 9]]

===============================================================================
5. APPROACH COMPARISON
===============================================================================
Approach 1 — -inf marker:
    Time: O(m*n + z*(m+n)); worst O(m*n*(m+n))
    Extra space: O(1)
    Uses a special temporary value inside the matrix.

Approach 2 — tracking arrays:
    Time: O(m*n)
    Extra space: O(m+n)
    Uses separate arrays to record affected rows and columns.

Approach 2 is more efficient in time. Approach 1 uses less auxiliary space.

===============================================================================
6. INTERVIEW EXPLANATION
===============================================================================
Approach 1:
"I find each original zero and mark its row and column using a temporary
sentinel. After the scan, I convert all sentinel markers to zero."

Approach 2:
"I use one array for rows and one for columns. In the first pass I record
which rows and columns contain original zeroes. In the second pass I zero
a cell if its row or column is marked."

===============================================================================
7. COMMON FOLLOW-UP QUESTIONS
===============================================================================
Q1. Why not immediately zero the row and column?
A. Newly created zeroes could be mistaken for original zeroes.

Q2. Why is row_track length r?
A. There is one tracking slot for every row.

Q3. Why is col_track length c?
A. There is one tracking slot for every column.

Q4. Why use OR in the second pass?
A. A cell must become zero if its row OR its column was marked.

Q5. Which approach has O(m*n) time?
A. Approach 2.

===============================================================================
8. EDGE CASES
===============================================================================
- Matrix has no zeroes.
- One original zero.
- Multiple zeroes in the same row or column.
- A single row or a single column.
- Every element is zero.

LeetCode 73 guarantees a non-empty matrix. For general code, check for an
empty matrix before accessing matrix[0].

===============================================================================
9. REVISION CHECKLIST
===============================================================================
[ ] I can explain why immediate zeroing causes cascading changes.
[ ] I understand the -inf marker in Approach 1.
[ ] I know to call self.markinfinit(...).
[ ] I know row_track has r slots and col_track has c slots.
[ ] I can explain the OR condition in Approach 2.
[ ] I can state both approaches' time and space complexity.

===============================================================================
10. MEMORY TRICK
===============================================================================
Approach 1: FIND -> MARK -> CONVERT
Approach 2: RECORD ROW/COLUMN -> APPLY ZEROES

===============================================================================
11. PRACTICE LINK
===============================================================================
https://leetcode.com/problems/set-matrix-zeroes/

===============================================================================
12. TEST CASES
===============================================================================
"""

class SolutionApproach1:
    def markinfinit(self, row, col, matrix):
        r, c = len(matrix), len(matrix[0])
        for i in range(r):
            if matrix[i][col] != 0:
                matrix[i][col] = float("-inf")
        for j in range(c):
            if matrix[row][j] != 0:
                matrix[row][j] = float("-inf")

    def setZeroes(self, matrix):
        if not matrix or not matrix[0]:
            return
        r, c = len(matrix), len(matrix[0])
        for i in range(r):
            for j in range(c):
                if matrix[i][j] == 0:
                    self.markinfinit(i, j, matrix)
        for i in range(r):
            for j in range(c):
                if matrix[i][j] == float("-inf"):
                    matrix[i][j] = 0


class SolutionApproach2:
    def setZeroes(self, matrix):
        if not matrix or not matrix[0]:
            return
        r, c = len(matrix), len(matrix[0])
        col_track = [0] * c
        row_track = [0] * r
        for i in range(r):
            for j in range(c):
                if matrix[i][j] == 0:
                    col_track[j] = -1
                    row_track[i] = -1
        for i in range(r):
            for j in range(c):
                if col_track[j] == -1 or row_track[i] == -1:
                    matrix[i][j] = 0


def run_tests():
    cases = [
        ([[1, 1, 1], [1, 0, 1], [1, 1, 1]],
         [[1, 0, 1], [0, 0, 0], [1, 0, 1]]),
        ([[1, 2, 3], [4, 0, 6], [7, 8, 9]],
         [[1, 0, 3], [0, 0, 0], [7, 0, 9]]),
        ([[0, 1], [1, 1]], [[0, 0], [0, 1]]),
        ([[1, 2, 0]], [[0, 0, 0]]),
        ([[1], [0], [3]], [[0], [0], [0]]),
        ([[1, 2], [3, 4]], [[1, 2], [3, 4]]),
        ([[0, 0], [0, 0]], [[0, 0], [0, 0]]),
        ([[1, 0, 3], [4, 5, 6], [0, 8, 9]],
         [[0, 0, 0], [0, 0, 6], [0, 0, 0]]),
    ]
    for solver_class in (SolutionApproach1, SolutionApproach2):
        for original, expected in cases:
            matrix = [row[:] for row in original]
            solver_class().setZeroes(matrix)
            assert matrix == expected, (solver_class.__name__, original, matrix, expected)
    print("All 16 tests passed (8 cases for each approach).")


if __name__ == "__main__":
    run_tests()
