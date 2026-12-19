# ============================================================
# PROBLEM 17: CHECK PALINDROME STRING
# Pattern: Two Pointers — Opposite Direction + Recursion
# ============================================================
#
# Problem:
# Given a string s, check whether it is a palindrome.
# A palindrome reads the same forward and backward.
#
# Example:
# Input:  s = "madam"
# Output: True
#
# Explanation:
# Reading "madam" from left to right or right to left gives
# the same string.
#
# APPROACH:
# 1. Set low = 0 (first character).
# 2. Set high = len(s) - 1 (last character).
# 3. Compare s[low] and s[high].
# 4. If they are different, return False.
# 5. If they are the same, move low forward and high backward.
# 6. Repeat recursively until the pointers meet or cross.
# 7. If all compared pairs match, return True.
#
# WHY IT WORKS:
# A palindrome must have matching characters at equal distances
# from the beginning and end. Each recursive call checks the
# next pair moving inward. If any pair differs, the string
# cannot be a palindrome. If the pointers meet or cross without
# finding a mismatch, every required pair matched.
#
# NOTE:
# This solution checks the exact string. It is case-sensitive
# and does not ignore spaces or punctuation.
#
# ============================================================
# SOLUTION 1: RECURSIVE TWO POINTERS
# ============================================================

class Solution:
    def isPalindrome(self, s):
        low = 0
        high = len(s) - 1

        def ref(low, high):
            # Base case: all character pairs have matched.
            if low >= high:
                return True

            # A mismatch means the string is not a palindrome.
            if s[low] != s[high]:
                return False

            # Check the next pair, moving both pointers inward.
            return ref(low + 1, high - 1)

        return ref(low, high)


# ============================================================
# DRY RUN: RECURSIVE SOLUTION
# ============================================================
#
# Input: s = "madam"
#
# Index:  0 1 2 3 4
# Char:   m a d a m
#
# Initial: low = 0, high = 4
#
# Call ref(0, 4):
# Compare s[0] and s[4] -> 'm' == 'm'
# Next call: ref(1, 3)
#
# Call ref(1, 3):
# Compare s[1] and s[3] -> 'a' == 'a'
# Next call: ref(2, 2)
#
# Call ref(2, 2):
# low >= high, so return True.
#
# The True result returns through the previous calls.
# Final result: True
#
# Example with a mismatch:
# s = "hello"
# Compare 'h' and 'o' -> different
# Return False immediately.
#
# ============================================================
# SOLUTION 2: ITERATIVE TWO POINTERS
# ============================================================

class IterativeSolution:
    def isPalindrome(self, s):
        low = 0
        high = len(s) - 1

        while low < high:
            if s[low] != s[high]:
                return False

            low += 1
            high -= 1

        return True


# ============================================================
# COMPLEXITY ANALYSIS
# ============================================================
#
# Let n = len(s).
#
# RECURSIVE SOLUTION:
#
# Time Complexity: O(n)
# At most about n/2 character pairs are compared. Big-O ignores
# the constant factor 1/2, so the time complexity is O(n).
#
# Auxiliary Space Complexity: O(n)
# Recursive calls use the call stack. The maximum recursion
# depth is about n/2, which simplifies to O(n).
#
# ITERATIVE SOLUTION:
#
# Time Complexity: O(n)
# At most about n/2 character pairs are compared.
#
# Auxiliary Space Complexity: O(1)
# Only the low and high pointer variables are used.
#
# ============================================================
# INTERVIEW EXPLANATION
# ============================================================
#
# "I used the two-pointer technique to check whether the string
# is a palindrome. I initialized one pointer at the first
# character and another at the last character. I compared the
# characters at both positions. If they were different, I
# returned False. Otherwise, I moved both pointers inward and
# repeated the check. If all pairs matched, I returned True.
# The time complexity is O(n). The iterative approach uses
# O(1) auxiliary space, while the recursive approach uses O(n)
# call-stack space."
#
# ============================================================
# COMMON INTERVIEW FOLLOW-UP QUESTIONS
# ============================================================
#
# Q1. What is a palindrome?
# A. A string that reads the same forward and backward.
#
# Q2. Why initialize high as len(s) - 1?
# A. Python indexing starts at 0, so the last character is at
#    index len(s) - 1.
#
# Q3. Why do we stop when low >= high?
# A. All required pairs have already been checked. A middle
#    character in an odd-length string does not need comparison.
#
# Q4. What happens when a mismatch is found?
# A. Return False immediately because the string is not a
#    palindrome.
#
# Q5. What is the time complexity?
# A. O(n), because at most about n/2 pairs are compared.
#
# Q6. What is the recursive auxiliary space complexity?
# A. O(n), because recursive calls are stored on the call stack.
#
# Q7. What is the iterative auxiliary space complexity?
# A. O(1), because only a fixed number of variables are used.
#
# Q8. What happens with an empty string?
# A. It returns True because there are no mismatched characters.
#
# Q9. Is "Madam" a palindrome in this implementation?
# A. No. The comparison is case-sensitive, so 'M' and 'm'
#    are considered different characters.
#
# Q10. How can we make the check case-insensitive?
# A. Convert the string to lowercase before comparing characters.
#    If a problem asks to ignore spaces or punctuation too,
#    normalize those characters as well.
#
# ============================================================
# EDGE CASES
# ============================================================
#
# ""         -> True
# "a"        -> True
# "aa"       -> True
# "ab"       -> False
# "madam"    -> True
# "racecar"  -> True
# "hello"    -> False
# "Madam"    -> False (case-sensitive)
#
# ============================================================
# REVISION CHECKLIST
# ============================================================
#
# [ ] Initialize low = 0.
# [ ] Initialize high = len(s) - 1.
# [ ] Compare s[low] and s[high].
# [ ] Return False if the characters differ.
# [ ] Move low forward and high backward.
# [ ] Stop when low >= high.
# [ ] Return True if all pairs match.
# [ ] State O(n) time complexity.
# [ ] State O(n) recursive or O(1) iterative auxiliary space.
#
# MEMORY TRICK:
# Compare both ends -> Mismatch means False -> Move inward.
#
# Practice link:
# https://www.geeksforgeeks.org/problems/palindrome-string0817/1
#
# ============================================================
# TEST CASES
# ============================================================

if __name__ == "__main__":
    recursive = Solution()
    iterative = IterativeSolution()

    test_cases = [
        ("madam", True),
        ("hello", False),
        ("racecar", True),
        ("ab", False),
        ("aa", True),
        ("a", True),
        ("", True),
        ("Madam", False),
    ]

    for value, expected in test_cases:
        assert recursive.isPalindrome(value) == expected
        assert iterative.isPalindrome(value) == expected

    print("All test cases passed!")

# ============================================================
