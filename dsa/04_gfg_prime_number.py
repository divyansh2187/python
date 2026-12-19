"""
GeeksforGeeks — Prime Number
Pattern: Math / Divisibility / Square Root
Practice link: https://www.geeksforgeeks.org/problems/prime-number/1

A prime number is greater than 1 and has exactly two positive factors:
1 and itself.
"""


class Solution:
    def isPrime(self, n: int) -> bool:
        from math import isqrt

        if n <= 1:
            return False

        for i in range(2, isqrt(n) + 1):
            if n % i == 0:
                return False

        return True


"""
EASY EXPLANATION
----------------
1. If n <= 1, it is not prime.
2. Check possible divisors from 2 up to sqrt(n).
3. If n % i == 0, i divides n exactly, so n is not prime.
4. If no divisor is found, n is prime.

Why stop at sqrt(n)?
Factors occur in pairs. If one factor is greater than sqrt(n),
its paired factor must be smaller than sqrt(n).

DRY RUN — n = 17
----------------
isqrt(17) = 4, so check i = 2, 3, 4.

i = 2: 17 % 2 = 1 -> continue
i = 3: 17 % 3 = 2 -> continue
i = 4: 17 % 4 = 1 -> continue

No divisor found -> True.

DRY RUN — n = 25
----------------
isqrt(25) = 5.

i = 2: 25 % 2 = 1 -> continue
i = 3: 25 % 3 = 1 -> continue
i = 4: 25 % 4 = 1 -> continue
i = 5: 25 % 5 = 0 -> False.

PATTERN AND MEMORY TRICK
------------------------
HANDLE -> LOOP -> CHECK -> RETURN

- HANDLE: if n <= 1, return False
- LOOP:   check i from 2 through sqrt(n)
- CHECK:  if n % i == 0, return False
- RETURN: if no divisor is found, return True

COMPLEXITY
----------
Time: O(sqrt(n))
Space: O(1)

INTERVIEW EXPLANATION
---------------------
"I first handle numbers less than or equal to 1, because they are not
prime. Then I check divisibility from 2 up to the square root of n.
If any number divides n exactly, I return False immediately. If no
divisor is found, I return True. Checking only up to the square root
is sufficient because factors occur in pairs. The time complexity is
O(sqrt(n)) and the auxiliary space complexity is O(1)."

TEST CASES
----------
2  -> True
3  -> True
4  -> False
17 -> True
25 -> False
1  -> False
0  -> False
-7 -> False
"""


if __name__ == "__main__":
    solution = Solution()
    for number in [2, 3, 4, 17, 25, 1, 0, -7]:
        print(f"{number} -> {solution.isPrime(number)}")
