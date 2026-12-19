"""
Armstrong Number — Python Solution

PATTERN:
Math / Digit Manipulation

YOUR SOLUTION:
"""


class Solution:
    def armstrongNumber(self, n: int) -> bool:
        numb = n
        lent = len(str(n))
        target = 0

        for i in range(0, lent):
            el = numb % 10
            target = target + el ** lent
            numb = numb // 10

        if n == target:
            return True
        return False


"""
EASY EXPLANATION
----------------
1. `numb = n` stores a copy of the original number.
2. `lent = len(str(n))` counts the number of digits.
3. `target = 0` stores the sum of each digit raised to `lent`.
4. `numb % 10` extracts the last digit.
5. `el ** lent` raises that digit to the power of the number of digits.
6. `numb // 10` removes the last digit.
7. Compare `target` with the original number `n`.

DRY RUN
-------
Input: n = 153
Number of digits (`lent`) = 3

Start: numb = 153, target = 0

Iteration 1:
    el = 153 % 10 = 3
    target = 0 + 3**3 = 27
    numb = 153 // 10 = 15

Iteration 2:
    el = 15 % 10 = 5
    target = 27 + 5**3 = 152
    numb = 15 // 10 = 1

Iteration 3:
    el = 1 % 10 = 1
    target = 152 + 1**3 = 153
    numb = 1 // 10 = 0

Final comparison:
    n == target
    153 == 153 -> True

COMPLEXITY
----------
Let d be the number of digits in n.
- Time: O(d) for the digit loop, plus the cost of converting n to a string.
  Since d = O(log n), this is O(log n) in the usual digit-count analysis.
- Auxiliary space: O(1) apart from the temporary string used by `len(str(n))`.

MEMORY TRICK
------------
COUNT -> EXTRACT -> POWER -> ADD -> REMOVE -> COMPARE

- COUNT:    lent = len(str(n))
- EXTRACT:  el = numb % 10
- POWER:    el ** lent
- ADD:      target += el ** lent
- REMOVE:   numb //= 10
- COMPARE:  n == target

INTERVIEW EXPLANATION
---------------------
"First, I count the digits in the number. Then I extract each digit using
modulo 10, raise it to the power of the total number of digits, and add
that value to a running sum. I remove each processed digit using integer
division by 10. Finally, I compare the sum with the original number.
If they are equal, the number is an Armstrong number."

TEST CASES
----------
153  -> True
9474 -> True
123  -> False
7    -> True
"""


if __name__ == "__main__":
    solution = Solution()
    test_cases = [153, 9474, 123, 7]

    for number in test_cases:
        print(f"{number} -> {solution.armstrongNumber(number)}")
