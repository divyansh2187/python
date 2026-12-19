"""
Print GFG N Times
Pattern: Recursion / Linear Recursion

ORIGINAL PROBLEM LINK
https://www.geeksforgeeks.org/problems/print-gfg-n-times/1

USER'S APPROACH
---------------
Start a counter at 1. Print "GFG" and recursively increase the counter
until it becomes greater than n.

OPTIMAL APPROACH
----------------
The user's approach is optimal for this task. Since "GFG" must be printed
exactly n times, at least n print operations are required. The recursive
solution performs one print per call and stops at the base condition.
"""


class Solution:
    def printGfg(self, n: int) -> None:
        count = 1

        def recur(count):
            if count > n:
                return

            print("GFG", end=" ")
            recur(count + 1)

        recur(count)


if __name__ == "__main__":
    solution = Solution()
    solution.printGfg(3)
    print()


"""
EASY EXPLANATION
----------------
1. Start count at 1.
2. If count is greater than n, stop recursion.
3. Print "GFG".
4. Call the function again with count + 1.
5. Repeat until "GFG" has been printed n times.

DRY RUN — n = 3
----------------
recur(1): print GFG, call recur(2)
recur(2): print GFG, call recur(3)
recur(3): print GFG, call recur(4)
recur(4): count > n, stop.

Output:
GFG GFG GFG

PATTERN
-------
Recursion / Linear Recursion
Each recursive call performs one print and moves the counter forward.

MEMORY TRICK
------------
BASE CASE -> PRINT -> INCREMENT -> RECURSE

TIME COMPLEXITY
---------------
O(n): the function prints "GFG" n times and makes one extra call
to reach the base condition.

AUXILIARY SPACE COMPLEXITY
--------------------------
O(n): the recursive call stack grows to a depth of n + 1.

INTERVIEW EXPLANATION
---------------------
"I use linear recursion to print GFG exactly n times. I start the
counter at 1. If the counter becomes greater than n, the base case
stops the recursion. Otherwise, I print GFG and call the function
again with the counter increased by one. This repeats until the
base condition is reached. The time complexity is O(n), and the
auxiliary space complexity is O(n)."

NOTE
----
For large n, Python may raise RecursionError because of its recursion
depth limit. The problem constraints should be checked.
"""
