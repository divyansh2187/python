"""
1 to N Without Loop
Pattern: Recursion / Linear Recursion

ORIGINAL PROBLEM LINK
https://www.geeksforgeeks.org/problems/print-1-to-n-without-using-loops3621/1

USER'S APPROACH
The user's recursive solution starts at 1, prints the current count,
and calls itself with count + 1 until count becomes greater than n.

OPTIMAL APPROACH
The user's approach is already optimal for this task. Every number must
be printed once, so the time complexity cannot be better than O(n).
The implementation below uses the same approach with a helper function.

EASY EXPLANATION
1. Start the count at 1.
2. If count is greater than n, stop recursion.
3. Otherwise, print count.
4. Call the function again with count + 1.
5. Repeat until the base condition is reached.

DRY RUN — n = 5
recur(1): print 1, call recur(2)
recur(2): print 2, call recur(3)
recur(3): print 3, call recur(4)
recur(4): print 4, call recur(5)
recur(5): print 5, call recur(6)
recur(6): 6 > 5, stop

Output:
1 2 3 4 5

PATTERN
Recursion / Linear Recursion

MEMORY TRICK
BASE CASE -> PRINT -> INCREMENT -> RECURSE

TIME COMPLEXITY
O(n): n numbers are printed, with one additional call to reach the base case.

AUXILIARY SPACE COMPLEXITY
O(n): the recursive call stack holds up to n + 1 calls before returning.

INTERVIEW EXPLANATION
"I use linear recursion to print numbers from 1 to n. I start with
count equal to 1. If count becomes greater than n, the base case stops
the recursion. Otherwise, I print count and call the function with
count + 1. Each number is printed once. The time complexity is O(n),
and the auxiliary stack space is O(n)."

NOTE
For large n, Python may raise RecursionError because of its recursion
depth limit. Check the problem constraints.
"""


class Solution:
    def printTillN(self, n):
        def recur(count):
            if count > n:
                return
            print(count, end=" ")
            recur(count + 1)

        recur(1)


if __name__ == "__main__":
    solution = Solution()
    solution.printTillN(5)
    print()
