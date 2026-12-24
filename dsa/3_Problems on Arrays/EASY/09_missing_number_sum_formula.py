"""
30. MISSING NUMBER
Pattern: Array + Mathematical Formula (Expected Sum)

PROBLEM STATEMENT
-----------------
An array contains n distinct numbers chosen from the range 0 to n.
Exactly one number is missing. Return the missing number.

Example:
    arr = [3, 0, 1]
    Output = 2

APPROACH: SUM FORMULA
--------------------
The sum of all integers from 0 to n is:

    expected_sum = n * (n + 1) // 2

Then calculate the sum of the values present in the array:

    actual_sum = sum(arr)

The missing number is:

    missing = expected_sum - actual_sum

Why is n = len(arr)?
--------------------
The full range contains n + 1 numbers: 0, 1, 2, ..., n.
One number is missing, so the array contains n numbers.
Therefore, len(arr) equals n, the largest number in the original range.

CORRECT IMPLEMENTATION
----------------------
"""


class Solution:
    def missingNumber(self, arr: list[int]) -> int:
        n = len(arr)
        expected_sum = n * (n + 1) // 2

        total = 0
        for value in arr:
            total += value

        return expected_sum - total


"""
WHY THE FORMULA WORKS
--------------------
For n = 3, the complete range is:

    0 + 1 + 2 + 3 = 6

If arr = [3, 0, 1], its actual sum is:

    3 + 0 + 1 = 4

The missing number is:

    6 - 4 = 2

The expected sum includes every number. The actual sum includes every number
except the missing one. Subtracting the actual sum leaves exactly the missing
number.

VISUAL EXAMPLE
--------------
Complete range:  [0, 1, 2, 3]
Array provided:  [3, 0, 1]
Missing value:       2

Expected sum = 3 * (3 + 1) // 2 = 6
Actual sum   = 3 + 0 + 1 = 4
Answer       = 6 - 4 = 2

DRY RUN
-------
Input:
    arr = [3, 0, 1]

1. n = len(arr) = 3
2. expected_sum = 3 * (3 + 1) // 2 = 6
3. total starts at 0.
4. Read 3: total = 0 + 3 = 3
5. Read 0: total = 3 + 0 = 3
6. Read 1: total = 3 + 1 = 4
7. Return expected_sum - total = 6 - 4 = 2


COMPLEXITY ANALYSIS
-------------------
Let n be the number of elements in arr.

Time Complexity: O(n)
- Calculating the expected sum takes O(1).
- Traversing arr to calculate its sum takes O(n).
- Subtraction takes O(1).

Auxiliary Space: O(1)
- Only a fixed number of variables are used.
- No additional array or data structure is created.

ALTERNATIVE: PYTHON BUILT-IN SUM
--------------------------------
The loop can be replaced with:

    total = sum(arr)

This is also O(n) time and O(1) auxiliary space for this use.

FULL ALTERNATIVE IMPLEMENTATION
-------------------------------
class Solution:
    def missingNumber(self, arr: list[int]) -> int:
        n = len(arr)
        expected_sum = n * (n + 1) // 2
        return expected_sum - sum(arr)


ALTERNATIVE APPROACH: XOR
-------------------------
XOR is another O(n) time and O(1) auxiliary-space approach.

class Solution:
    def missingNumber(self, arr: list[int]) -> int:
        n = len(arr)
        answer = n

        for i, value in enumerate(arr):
            answer ^= i ^ value

        return answer

XOR facts:
- x ^ x = 0
- x ^ 0 = x
- XOR is associative and commutative.

Every number that appears in both the complete range and the array cancels
out, leaving only the missing number.

The sum formula is usually easier to explain in Python. XOR is useful to know
as an alternative, especially in languages with fixed-width integer limits.


INTERVIEW EXPLANATION
---------------------
"I know the complete range is from 0 to n, where n is the array length.
The expected sum of that range is n times (n + 1) divided by 2. I calculate
the actual sum of the array and subtract it from the expected sum. The
difference is the missing number. This takes O(n) time and O(1) auxiliary
space."


COMMON FOLLOW-UP QUESTIONS
--------------------------
1. Why is n equal to len(arr)?
   The original range has n + 1 values. Exactly one is missing, leaving n
   values in the array.

2. Why do we use // instead of /?
   // performs integer division and returns an integer for integer operands.

3. Is this the most efficient approach?
   It is optimal in asymptotic time and auxiliary space: O(n) time and O(1)
   auxiliary space. XOR has the same complexity.

4. Can the array be sorted?
   The sum formula does not require sorting.

5. What if the missing number is 0?
   The expected sum minus the actual sum correctly returns 0.

6. What if the missing number is n?
   The expected sum includes n, so the difference correctly returns n.


EDGE CASES
----------
- arr = [0]                 -> 1
- arr = [1]                 -> 0
- arr = [0, 1, 3]           -> 2
- arr = [0, 1, 2]           -> 3
- arr = []                  -> 0
- Missing number is 0.
- Missing number is n.

Assumption: input contains distinct values from 0 through n, with exactly
one value missing.


REVISION CHECKLIST
------------------
[ ] Set n = len(arr).
[ ] Calculate n * (n + 1) // 2.
[ ] Calculate the actual sum of the array.
[ ] Subtract actual sum from expected sum.
[ ] Return the difference.

MEMORY TRICK
------------
"Expected total minus actual total equals the missing number."

PRACTICE LINK
-------------
LeetCode:
https://leetcode.com/problems/missing-number/


TEST CASES
----------
"""
if __name__ == "__main__":
    solver = Solution()
    tests = [
        ([3, 0, 1], 2),
        ([0, 1], 2),
        ([9, 6, 4, 2, 3, 5, 7, 0, 1], 8),
        ([0], 1),
        ([1], 0),
        ([], 0),
        ([0, 1, 2], 3),
        ([1, 2, 3], 0),
        ([0, 2], 1),
        ([0, 1, 3], 2),
    ]

    for number, (arr, expected) in enumerate(tests, start=1):
        actual = solver.missingNumber(arr)
        assert actual == expected, (
            f"Test {number} failed: expected {expected}, got {actual}"
        )

    print(f"All {len(tests)} test cases passed.")
