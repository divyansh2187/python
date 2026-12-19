"""
Recursion: Sum of Cubes from 1 to N
Pattern: Recursion / Linear Recursion with Accumulator

ORIGINAL PROBLEM LINK
https://www.geeksforgeeks.org/problems/sum-of-series/1

USER'S APPROACH
---------------
Initialize total to 0. Add the cube of the current n to total, then
recursively call the helper function with n - 1. Stop when n becomes 0.

OPTIMAL APPROACH
----------------
The accumulator-based recursive solution processes every value from n
down to 1 exactly once. It is optimal in asymptotic time for this
recursive approach: O(n) time and O(n) auxiliary recursion-stack space.
"""


class Solution:
    def sumOfSeries(self, n: int) -> int:
        total = 0

        def recursion(n):
            if n == 0:
                return

            nonlocal total
            total += n ** 3
            recursion(n - 1)

        recursion(n)
        return total


if __name__ == "__main__":
    solution = Solution()
    print(solution.sumOfSeries(3))


"""
EASY EXPLANATION
----------------
1. Initialize total with 0.
2. If n becomes 0, stop recursion.
3. Add n ** 3 to total.
4. Call recursion(n - 1) to process the next smaller number.
5. When recursion finishes, return total.
6. nonlocal total lets the inner function update the variable
   declared in sumOfSeries().

DRY RUN — n = 3
----------------
Call           Calculation          total
recursion(3)   0 + 3**3 = 27        27
recursion(2)   27 + 2**3 = 35       35
recursion(1)   35 + 1**3 = 36       36
recursion(0)   Base case; stop      36

Returned result:
36

PATTERN
-------
Recursion / Linear Recursion with an Accumulator.

MEMORY TRICK
------------
BASE CASE -> ADD CUBE -> DECREASE N -> RECURSE

TIME COMPLEXITY
---------------
O(n): one cube is calculated and added for each integer from n to 1.

AUXILIARY SPACE COMPLEXITY
--------------------------
O(n): the recursive call stack can contain up to n + 1 active calls.

INTERVIEW EXPLANATION
---------------------
"I initialize an accumulator named total to zero. The recursive helper
adds the cube of the current n to total, then calls itself with n - 1.
When n reaches zero, the base case stops recursion. Finally, I return
the accumulated sum. The time complexity is O(n), and the auxiliary
space complexity is O(n) because of the recursion stack."

NOTE
----
This solution assumes n >= 0. For very large n, Python may raise
RecursionError because of its recursion depth limit.
"""
