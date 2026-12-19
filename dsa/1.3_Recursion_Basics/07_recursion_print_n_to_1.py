# Recursion: Print N to 1

# User's solution
class Solution:
    def printNos(self, n: int) -> None:
        def recur(count):
            if count == 0:
                return
            print(count, end=" ")
            recur(count - 1)

        recur(n)


# Explanation
# 1. Start the recursive function with count = n.
# 2. If count becomes 0, stop recursion (base case).
# 3. Print the current count.
# 4. Call the function again with count - 1.
#
# Example: n = 5
# recur(5) prints 5, then calls recur(4)
# recur(4) prints 4, then calls recur(3)
# recur(3) prints 3, then calls recur(2)
# recur(2) prints 2, then calls recur(1)
# recur(1) prints 1, then calls recur(0)
# recur(0) stops.
#
# Output:
# 5 4 3 2 1
#
# Recursion pattern:
# Linear recursion - decreasing counter.
#
# Memory trick:
# BASE CASE -> PRINT -> DECREASE -> RECURSE
#
# Complexity:
# Time: O(n), because the function prints n numbers.
# Auxiliary space: O(n), because up to n recursive calls are on the call stack.
#
# Interview explanation:
# I use a recursive helper function that prints the current count,
# then calls itself with count - 1. When the count reaches zero,
# the base case stops further calls.
#
# Note:
# This solution assumes n >= 0. Very large n may exceed Python's
# recursion depth limit.
