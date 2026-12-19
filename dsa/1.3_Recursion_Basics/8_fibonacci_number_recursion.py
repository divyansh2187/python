# ============================================================
# PROBLEM 18: FIBONACCI NUMBER
# Pattern: Recursion — Two Recursive Calls
# ============================================================
#
# Problem:
# Given an integer n, return the nth Fibonacci number.
#
# Fibonacci sequence:
# F(0) = 0
# F(1) = 1
# F(n) = F(n - 1) + F(n - 2), for n > 1
#
# Example:
# Input:  n = 4
# Output: 3
#
# Explanation:
# F(4) = F(3) + F(2) = 2 + 1 = 3
#
# APPROACH:
# 1. Create a recursive function recc(n).
# 2. If n == 0 or n == 1, return n.
# 3. Otherwise, return recc(n - 1) + recc(n - 2).
# 4. Return recc(n) from the main fib method.
#
# WHY IT WORKS:
# The first two Fibonacci values are already known: 0 and 1.
# Every later value is the sum of the two values before it.
# Each recursive call reduces n until it reaches 0 or 1.
# The returned values are added as the calls finish.
#
# ============================================================
# SOLUTION: SIMPLE RECURSION
# ============================================================

class Solution:
    def fib(self, n: int) -> int:
        def recc(n):
            # Base cases: F(0) = 0 and F(1) = 1.
            if n == 1 or n == 0:
                return n

            # Add the previous two Fibonacci numbers.
            return recc(n - 1) + recc(n - 2)

        return recc(n)


# ============================================================
# DRY RUN: n = 4
# ============================================================
#
# F(4) = F(3) + F(2)
#      = (F(2) + F(1)) + (F(1) + F(0))
#      = ((1 + 0) + 1) + (1 + 0)
#      = 2 + 1
#      = 3
#
# Result: 3
#
# ============================================================
# RECURSION TREE: n = 4
# ============================================================
#
#                         fib(4)
#                       /        \
#                   fib(3)      fib(2)
#                  /     \       /    \
#              fib(2)  fib(1) fib(1) fib(0)
#              /   \
#          fib(1) fib(0)
#
# Base cases:
# fib(1) returns 1.
# fib(0) returns 0.
#
# Notice that fib(2) is calculated more than once.
# This repeated work makes simple recursion inefficient.
#
# ============================================================
# COMPLEXITY ANALYSIS
# ============================================================
#
# Time Complexity: O(2^n)
# Each non-base call creates two recursive calls, causing
# repeated calculations. The running time grows exponentially.
#
# Auxiliary Space Complexity: O(n)
# The deepest chain of recursive calls is proportional to n.
# Active calls are stored on the call stack.
#
# ============================================================
# INTERVIEW EXPLANATION
# ============================================================
#
# "I used recursion based on the Fibonacci definition.
# I created two base cases: F(0) returns 0 and F(1) returns 1.
# For n greater than 1, I return the sum of fib(n - 1) and
# fib(n - 2). The time complexity is O(2^n) because the same
# Fibonacci values are recalculated multiple times. The
# auxiliary space complexity is O(n) due to the call stack."
#
# ============================================================
# COMMON INTERVIEW FOLLOW-UP QUESTIONS
# ============================================================
#
# Q1. What are the first two Fibonacci numbers?
# A. F(0) = 0 and F(1) = 1.
#
# Q2. What is the Fibonacci formula?
# A. F(n) = F(n - 1) + F(n - 2), for n > 1.
#
# Q3. What are the base cases?
# A. n == 0 returns 0, and n == 1 returns 1.
#
# Q4. Why are there two recursive calls?
# A. Each Fibonacci number is the sum of the previous two.
#
# Q5. What is the time complexity?
# A. O(2^n), because many values are calculated repeatedly.
#
# Q6. What is the auxiliary space complexity?
# A. O(n), because the deepest recursive call chain is O(n).
#
# Q7. Why is this solution inefficient?
# A. It recalculates the same Fibonacci values many times.
#
# Q8. How can we improve this recursive solution?
# A. Use memoization to store previously calculated results.
#
# Q9. Can Fibonacci be solved iteratively?
# A. Yes. Keep the previous two values and update them in a loop.
#
# Q10. What does the function return for n = 0?
# A. 0.
#
# ============================================================
# EDGE CASES
# ============================================================
#
# n = 0  -> 0
# n = 1  -> 1
# n = 2  -> 1
# n = 3  -> 2
# n = 4  -> 3
# n = 5  -> 5
# n = 6  -> 8
# n = 7  -> 13
#
# ============================================================
# REVISION CHECKLIST
# ============================================================
#
# [ ] Return n when n == 0 or n == 1.
# [ ] Add recc(n - 1) and recc(n - 2).
# [ ] Return the recursive result from the main method.
# [ ] Remember that repeated calls make simple recursion slow.
# [ ] State O(2^n) time and O(n) auxiliary space.
#
# MEMORY TRICK:
# First two values are known -> Add the previous two -> Repeat.
#
# Practice link:
# https://leetcode.com/problems/fibonacci-number/
#
# ============================================================
# TEST CASES
# ============================================================

if __name__ == "__main__":
    solution = Solution()

    test_cases = [
        (0, 0),
        (1, 1),
        (2, 1),
        (3, 2),
        (4, 3),
        (5, 5),
        (6, 8),
        (7, 13),
        (10, 55),
        (30, 832040),
    ]

    for n, expected in test_cases:
        assert solution.fib(n) == expected

    print("All test cases passed!")

# ============================================================
