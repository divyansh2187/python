"""
33. ROTATE IMAGE — TWO APPROACHES
Pattern: Matrix | Simulation | In-place | Two Pointers

PROBLEM
-------
Given an n x n matrix, rotate it 90 degrees clockwise.

LeetCode requires the original matrix to be modified in-place.

Example:
Input:
    [[1, 2, 3],
     [4, 5, 6],
     [7, 8, 9]]

Output:
    [[7, 4, 1],
     [8, 5, 2],
     [9, 6, 3]]


APPROACH 1: EXTRA MATRIX
-----------------------
Idea:
Create a second matrix to store the rotated result, then copy its rows
back into the original matrix.

Position mapping:
    clone[j][n - 1 - i] = matrix[i][j]

For every original element at row i, column j:
- Its new row is j.
- Its new column is n - 1 - i.

CODE — APPROACH 1
-----------------
"""

class Solution:
    def rotate_extra_matrix(self, matrix: list[list[int]]) -> None:
        row = len(matrix)
        col = len(matrix[0])

        clone = [[0 for _ in range(row)] for _ in range(col)]

        for i in range(row):
            for j in range(col):
                clone[j][col - 1 - i] = matrix[i][j]

        for i in range(row):
            matrix[i] = clone[i]


"""
APPROACH 1: VISUAL EXPLANATION
-----------------------------
Original:
    1  2  3
    4  5  6
    7  8  9

After placing every value using clone[j][n - 1 - i]:
    7  4  1
    8  5  2
    9  6  3

WHY IT WORKS
------------
A clockwise rotation maps each element from (i, j) to
(j, n - 1 - i). The second matrix stores each element at that
destination. Copying the new rows back updates the original matrix.

APPROACH 1: COMPLEXITY
----------------------
- Creating the clone matrix: O(n^2).
- Filling the clone matrix: O(n^2).
- Copying rows back: O(n).
- Total time: O(n^2).
- Auxiliary space: O(n^2), for the clone matrix.


APPROACH 2: TRANSPOSE + REVERSE EACH ROW
----------------------------------------
Idea:
Rotate the matrix in-place using two operations.

Step 1 — Transpose:
Swap matrix[i][j] with matrix[j][i].
Start the inner loop at j = i + 1 so that:
- Diagonal elements are not needlessly swapped.
- Each pair is swapped only once.

Step 2 — Reverse every row:
Use two pointers:
- low starts at the first element.
- high starts at the last element.
Swap them, then move low forward and high backward.

CODE — APPROACH 2
-----------------
"""

class SolutionOptimal:
    def rotate(self, matrix: list[list[int]]) -> None:
        row = len(matrix)
        col = len(matrix[0])

        # Step 1: Transpose the matrix.
        for i in range(row):
            for j in range(i + 1, col):
                matrix[i][j], matrix[j][i] = matrix[j][i], matrix[i][j]

        # Step 2: Reverse each row.
        for current_row in matrix:
            low = 0
            high = len(current_row) - 1

            while low < high:
                current_row[low], current_row[high] = (
                    current_row[high], current_row[low]
                )
                low += 1
                high -= 1


"""
APPROACH 2: VISUAL EXPLANATION
-----------------------------
Original:
    1  2  3
    4  5  6
    7  8  9

After transpose:
    1  4  7
    2  5  8
    3  6  9

After reversing each row:
    7  4  1
    8  5  2
    9  6  3

WHY IT WORKS
------------
Transposing swaps rows and columns across the main diagonal.
Reversing each row then produces the required 90-degree clockwise
rotation.

APPROACH 2: COMPLEXITY
----------------------
- Transpose: O(n^2).
- Reverse all rows: n rows, O(n) work per row = O(n^2).
- Total time: O(n^2).
- Auxiliary space: O(1), because swaps happen inside the original
  matrix and no extra matrix is created.


DRY RUN
-------
Input:
    [[1, 2, 3],
     [4, 5, 6],
     [7, 8, 9]]

Approach 1:
- Original matrix[0][1] is 2.
- Its destination is clone[1][2], because (i, j) becomes
  (j, n - 1 - i).
- Repeat for every element, then copy clone rows back.

Approach 2:
Transpose swaps:
- matrix[0][1] with matrix[1][0] (2 and 4).
- matrix[0][2] with matrix[2][0] (3 and 7).
- matrix[1][2] with matrix[2][1] (6 and 8).

After transpose:
    [[1, 4, 7],
     [2, 5, 8],
     [3, 6, 9]]

Reverse each row:
- [1, 4, 7] -> [7, 4, 1]
- [2, 5, 8] -> [8, 5, 2]
- [3, 6, 9] -> [9, 6, 3]


COMPARISON
----------
Approach                  Time       Auxiliary Space
Extra matrix              O(n^2)     O(n^2)
Transpose + reverse       O(n^2)     O(1)

Both approaches take O(n^2) time.
Approach 2 is preferred for LeetCode because it uses O(1) auxiliary
space and performs the rotation in-place.


INTERVIEW EXPLANATION
---------------------
Approach 1:
"I create a second matrix and map each original element at (i, j)
to (j, n - 1 - i). After filling the new matrix, I copy its rows
back into the original matrix. This takes O(n^2) time and O(n^2)
auxiliary space."

Approach 2:
"I first transpose the matrix by swapping elements across the main
diagonal. Then I reverse every row using two pointers. This rotates
the matrix in-place in O(n^2) time and O(1) auxiliary space."


COMMON FOLLOW-UP QUESTIONS
--------------------------
1. Why does the extra-matrix mapping use clone[j][n - 1 - i]?
   A 90-degree clockwise rotation moves (i, j) to (j, n - 1 - i).

2. Why does the transpose loop start j at i + 1?
   It avoids diagonal elements and prevents swapping each pair twice.

3. Why reverse rows after transposing?
   Transpose alone does not complete the required clockwise rotation.
   Reversing each row completes it.

4. Which approach is optimal for auxiliary space?
   Approach 2, because it uses O(1) auxiliary space.

5. Does the in-place method create another matrix?
   No. It swaps elements directly inside the original matrix.


EDGE CASES
----------
- 1 x 1 matrix: remains unchanged.
- 2 x 2 matrix: rotates correctly.
- Negative numbers: handled correctly.
- Duplicate values: handled correctly.

REVISION CHECKLIST
------------------
[ ] Remember the mapping (i, j) -> (j, n - 1 - i).
[ ] Understand how the extra matrix stores rotated positions.
[ ] For transpose, start j at i + 1.
[ ] Reverse each row using low and high pointers.
[ ] Know the difference in auxiliary space: O(n^2) vs O(1).

MEMORY TRICK
------------
Approach 1: Map every element to its rotated position.
Approach 2: Transpose first, then reverse every row.

PRACTICE LINK
-------------
https://leetcode.com/problems/rotate-image/

TEST CASES
----------
The LeetCode rotate method modifies matrix in-place and returns None.
"""

def _run_tests():
    tests = [
        ([[1, 2, 3], [4, 5, 6], [7, 8, 9]],
         [[7, 4, 1], [8, 5, 2], [9, 6, 3]]),
        ([[5]], [[5]]),
        ([[1, 2], [3, 4]], [[3, 1], [4, 2]]),
        ([[-1, -2], [-3, -4]], [[-3, -1], [-4, -2]]),
        ([[1, 1, 2], [2, 3, 3], [4, 4, 5]],
         [[4, 2, 1], [4, 3, 1], [5, 3, 2]]),
    ]

    for number, (original, expected) in enumerate(tests, 1):
        matrix_one = [row[:] for row in original]
        matrix_two = [row[:] for row in original]

        result_one = Solution().rotate_extra_matrix(matrix_one)
        result_two = SolutionOptimal().rotate(matrix_two)

        assert result_one is None, f"Approach 1 test {number}: expected None"
        assert result_two is None, f"Approach 2 test {number}: expected None"
        assert matrix_one == expected, (
            f"Approach 1 test {number}: got {matrix_one}, expected {expected}"
        )
        assert matrix_two == expected, (
            f"Approach 2 test {number}: got {matrix_two}, expected {expected}"
        )

    print(f"All {len(tests) * 2} tests passed (both approaches).")


if __name__ == "__main__":
    _run_tests()
