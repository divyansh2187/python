# ============================================================
# PROBLEM 5: FACTORIAL USING RECURSION
# Pattern: Recursion — Base Case + Recursive Case
# ============================================================
#
# Problem:
# Given a non-negative integer n, return its factorial.
#
# The factorial of n is the product of all positive integers
# from 1 to n.
#
# Example:
# Input:  n = 5
# Output: 120
#
# Explanation:
# 5! = 5 * 4 * 3 * 2 * 1 = 120
#
# Special cases:
# 0! = 1
# 1! = 1
#
# APPROACH:
# 1. Create a recursive function rec(n).
# 2. Set the base case: if n is 0 or 1, return 1.
# 3. Otherwise, multiply n by the factorial of n - 1.
# 4. Call rec(n) from the main factorial method.
# 5. Return the result of that recursive call.
#
# WHY IT WORKS:
# Factorial follows this mathematical relationship:
#
# n! = n * (n - 1)!
#
# For example:
# 5! = 5 * 4!
# 4! = 4 * 3!
#
# Each call reduces n by 1. Eventually n becomes 1 or 0,
# where the base case returns 1. The pending multiplications
# then happen as the recursive calls return.
#
# ============================================================
# SOLUTION: RECURSION
# ============================================================

class Solution:
    def factorial(self, n: int) -> int:
        # Base case: 0! and 1! are both 1.
        def rec(n):
            if n == 0 or n == 1:
                return 1

            # Multiply the current number by the next factorial.
            return n * rec(n - 1)

        # Return the result from the recursive function.
        return rec(n)


# ============================================================
# DRY RUN
# ============================================================
#
# Input: n = 5
#
# RECURSIVE CALLS (going down):
#
# rec(5) -> 5 * rec(4)
# rec(4) -> 4 * rec(3)
# rec(3) -> 3 * rec(2)
# rec(2) -> 2 * rec(1)
# rec(1) -> 1  (base case)
#
# RETURNS (coming back up):
#
# rec(1) = 1
# rec(2) = 2 * 1  = 2
# rec(3) = 3 * 2  = 6
# rec(4) = 4 * 6  = 24
# rec(5) = 5 * 24 = 120
#
# Result: 120
#
# ============================================================
# COMPLEXITY ANALYSIS
# ============================================================
#
# Time Complexity: O(n)
# The function makes one recursive call for each number until
# it reaches the base case. There are about n calls.
#
# Auxiliary Space Complexity: O(n)
# Each recursive call is stored on the call stack until the
# base case is reached. The maximum recursion depth is O(n).
#
# ============================================================
# INTERVIEW EXPLANATION
# ============================================================
#
# "I used recursion to calculate the factorial. First, I defined
# the base case where n is 0 or 1, because the factorial of both
# values is 1. For all other values, I return n multiplied by
# the factorial of n - 1. This reduces the problem until the
# base case is reached. The time complexity is O(n), and the
# auxiliary space complexity is O(n) because of the recursive
# call stack."
#
# ============================================================
# COMMON INTERVIEW FOLLOW-UP QUESTIONS
# ============================================================
#
# Q1. What is the base case in this solution?
# A. n == 0 or n == 1. Both return 1.
#
# Q2. Why does 0! equal 1?
# A. It is the standard mathematical definition of factorial
#    and makes the factorial rules work consistently.
#
# Q3. What is the recursive case?
# A. Return n * rec(n - 1).
#
# Q4. Why must n decrease in every recursive call?
# A. It moves the problem toward the base case and prevents
#    infinite recursion.
#
# Q5. What happens if the base case is missing?
# A. The function keeps calling itself until Python raises a
#    RecursionError.
#
# Q6. Why is the space complexity O(n)?
# A. Each call waits for the next call to finish, so up to n
#    function calls can remain on the call stack.
#
# Q7. Can factorial be calculated using a loop?
# A. Yes. An iterative solution can use O(1) auxiliary space,
#    while this recursive solution uses O(n) call-stack space.
#
# Q8. What is the time complexity?
# A. O(n), because the function makes a linear number of calls.
#
# ============================================================
# EDGE CASES
# ============================================================
#
# n = 0  -> 1
# n = 1  -> 1
# n = 2  -> 2
# n = 3  -> 6
# n = 5  -> 120
# n = 6  -> 720
#
# Note:
# This implementation assumes n is a non-negative integer.
# Very large n may exceed Python's recursion depth.
#
# ============================================================
# REVISION CHECKLIST
# ============================================================
#
# [ ] Identify the base case.
# [ ] Return 1 when n is 0 or 1.
# [ ] Use n * rec(n - 1) for the recursive case.
# [ ] Make sure every recursive call moves toward the base case.
# [ ] Return rec(n) from the main method.
# [ ] State O(n) time and O(n) auxiliary space.
#
# MEMORY TRICK:
# Base case stops -> Recursive case multiplies -> Return upward.
#
# Practice link:
# https://www.geeksforgeeks.org/problems/factorial/0
#
# ============================================================
# TEST CASES
# ============================================================

if __name__ == "__main__":
    solution = Solution()

    assert solution.factorial(0) == 1
    assert solution.factorial(1) == 1
    assert solution.factorial(2) == 2
    assert solution.factorial(3) == 6
    assert solution.factorial(5) == 120
    assert solution.factorial(6) == 720

    print("All test cases passed!")

# ============================================================
