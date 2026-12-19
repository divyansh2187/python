"""
Recursion: Print N to 1
Pattern: Recursion / Linear Recursion

ORIGINAL PROBLEM LINK
https://www.geeksforgeeks.org/problems/print-n-to-1-without-loop/1

USER'S APPROACH
---------------
Start the recursive function with count = n. Print the current count,
then recursively call the function with count - 1 until count reaches 0.

OPTIMAL APPROACH
----------------
The user's recursive approach is optimal for this task. Every number
from n down to 1 must be printed once, so the time complexity is O(n).
The solution uses O(n) auxiliary stack space because of recursion.
"""


class Solution:
    def printNos(self, n: int) -> None:
        def recur(count):
            if count == 0:
                return
            print(count, end=" ")
            recur(count - 1)

        recur(n)


if __name__ == "__main__":
    solution = Solution()
    solution.printNos(5)
    print()


"""
EASY EXPLANATION
----------------
1. Start the recursive function with count = n.
2. If count becomes 0, stop recursion.
3. Print the current count.
4. Call the function again with count - 1.
5. Continue until the base condition is reached.

DRY RUN — n = 5
----------------
recur(5): print 5, call recur(4)
recur(4): print 4, call recur(3)
recur(3): print 3, call recur(2)
recur(2): print 2, call recur(1)
recur(1): print 1, call recur(0)
recur(0): count == 0, stop.

Output:
5 4 3 2 1

PATTERN
-------
Recursion / Linear Recursion — Decreasing Counter.

MEMORY TRICK
------------
BASE CASE -> PRINT -> DECREASE -> RECURSE

TIME COMPLEXITY
---------------
O(n): the function prints n numbers and makes one additional call
to reach the base condition.

AUXILIARY SPACE COMPLEXITY
--------------------------
O(n): up to n + 1 recursive calls are active before the base case
returns. Therefore, the recursion stack uses O(n) space.

INTERVIEW EXPLANATION
---------------------
"I use a recursive helper function that starts from n. It first checks
whether the count has reached zero. If so, recursion stops. Otherwise,
it prints the current count and calls itself with count - 1. This
continues until all numbers from n down to 1 have been printed.
The time complexity is O(n), and the auxiliary space complexity is O(n)."

NOTE
----
This solution assumes n >= 0. For very large n, Python may raise
RecursionError because of its recursion depth limit.
"""
