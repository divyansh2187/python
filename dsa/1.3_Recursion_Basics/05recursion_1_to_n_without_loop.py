"""
1 to N Without Loop
Pattern: Recursion / Linear Recursion
"""


class Solution:
    def printTillN(self, n):
        count = 1

        def recur(count):
            if count > n:
                return

            print(count, end=" ")
            recur(count + 1)

        recur(count)


"""
EASY EXPLANATION
----------------
1. Start count at 1.
2. If count becomes greater than n, stop recursion.
3. Print the current count.
4. Call the function again with count + 1.

DRY RUN — n = 5
----------------
recur(1): print 1, call recur(2)
recur(2): print 2, call recur(3)
recur(3): print 3, call recur(4)
recur(4): print 4, call recur(5)
recur(5): print 5, call recur(6)
recur(6): count > n, return.

Output:
1 2 3 4 5

PATTERN
-------
Recursion / Linear Recursion

MEMORY TRICK
------------
BASE CASE -> PRINT -> INCREMENT -> RECURSE

COMPLEXITY
----------
Time: O(n)
Auxiliary space: O(n), due to the recursion call stack.

INTERVIEW EXPLANATION
---------------------
"I use linear recursion. I start the count at 1. The recursive function
checks whether count is greater than n. If it is, the function returns.
Otherwise, it prints the current count and calls itself with count + 1.
This continues until the base condition is reached. The time complexity
is O(n), and the auxiliary space complexity is O(n)."

NOTE
----
For n close to Python's recursion limit, this approach may raise a
RecursionError depending on the execution environment.
"""


if __name__ == "__main__":
    solution = Solution()
    solution.printTillN(5)
    print()

