"""
LeetCode 9 — Palindrome Number
https://leetcode.com/problems/palindrome-number/

PATTERN: Math / Digit Manipulation — Reverse Half of a Number

OPTIMAL SOLUTION
This keeps your variable-based style (`num`, `result`, `el`), but
reverses only half of the number instead of reversing every digit.
"""


class Solution:
    def isPalindrome(self, x: int) -> bool:
        # Negative numbers cannot be palindromes.
        # A non-zero number ending in 0 cannot be a palindrome.
        if x < 0 or (x % 10 == 0 and x != 0):
            return False

        num = x
        result = 0

        while num > result:
            el = num % 10
            result = (result * 10) + el
            num = num // 10

        # Even number of digits: num == result
        # Odd number of digits: ignore the middle digit using result // 10
        if num == result or num == result // 10:
            return True
        return False


"""
EASY EXPLANATION
----------------
Your original code reversed the complete number. This version reverses
only the last half of the digits.

- el = num % 10: take the last digit.
- result = result * 10 + el: add it to the reversed half.
- num = num // 10: remove the last digit.
- Stop when num is no longer greater than result.
- Compare the two halves. For an odd number of digits, ignore the
  middle digit with result // 10.

DRY RUN: x = 1221
-----------------
Start: num = 1221, result = 0

Step 1:
    el = 1221 % 10 = 1
    result = 0 * 10 + 1 = 1
    num = 1221 // 10 = 122

Step 2:
    el = 122 % 10 = 2
    result = 1 * 10 + 2 = 12
    num = 122 // 10 = 12

Stop: num > result is false (12 > 12 is false).
Compare: num == result -> 12 == 12 -> True

ODD-LENGTH EXAMPLE: x = 121
---------------------------
After the loop: num = 1, result = 12
Ignore the middle digit: result // 10 = 1
Compare: num == result // 10 -> 1 == 1 -> True

MEMORY TRICK
------------
TAKE -> BUILD -> REMOVE -> COMPARE

1. TAKE:    el = num % 10
2. BUILD:   result = result * 10 + el
3. REMOVE:  num = num // 10
4. COMPARE: num == result OR num == result // 10

INTERVIEW EXPLANATION
---------------------
"I use the math and digit-manipulation approach. I first reject negative
numbers and non-zero numbers ending in zero. Then I extract digits from
the right side and build the reversed half. I stop when the reversed
half is at least as large as the remaining half. Finally, I compare
the two halves; for an odd number of digits, I ignore the middle digit.
This takes O(log n) time and O(1) extra space."

COMPLEXITY
----------
Time:  O(log n) — approximately half the digits are processed.
Space: O(1)    — only a fixed number of variables are used.

TEST CASES
----------
121    -> True
-121   -> False
10     -> False
0      -> True
1221   -> True
123    -> False
"""


if __name__ == "__main__":
    solution = Solution()
    test_cases = [121, -121, 10, 0, 1221, 123]

    for number in test_cases:
        print(f"{number} -> {solution.isPalindrome(number)}")
