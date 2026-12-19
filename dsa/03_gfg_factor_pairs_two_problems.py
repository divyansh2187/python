"""
GEEKSFORGEEKS — FACTOR PAIRS / SQUARE ROOT PATTERN
Two related problems:
1. Count Number of Factors
2. Get All Divisors

SHARED IDEA:
If i divides n, then n // i is also a divisor.
At least one factor in each pair is <= sqrt(n), so loop only to sqrt(n).
If i * i == n, the pair is the same factor and must be handled once.
"""

# QUESTION 1: COUNT NUMBER OF FACTORS
# GFG reference for the factor-pair method:
# https://www.geeksforgeeks.org/maths/factors-of-a-number/
# (I could not verify a dedicated practice-page URL for this exact title.)
#
# Example: n = 25 -> factors are 1, 5, 25 -> answer = 3

class CountFactors:
    def countFactors(self, n: int) -> int:
        from math import isqrt

        result = 0

        for i in range(1, isqrt(n) + 1):
            if n % i == 0:
                result += 2

                # Perfect square: count its square root only once.
                if i * i == n:
                    result -= 1

        return result


# QUESTION 2: GET ALL DIVISORS
# GFG practice link: https://www.geeksforgeeks.org/problems/all-divisors-of-a-number/1
#
# Example: n = 36 -> [1, 2, 3, 4, 6, 9, 12, 18, 36]

class GetDivisors:
    def getDivisors(self, n: int) -> list[int]:
        from math import isqrt

        result = []

        for i in range(1, isqrt(n) + 1):
            if n % i == 0:
                result.append(i)

                # Do not add the square root twice.
                if i * i != n:
                    result.append(n // i)

        result.sort()
        return result


"""
EASY EXPLANATION — SHARED PATTERN
---------------------------------
Factors come in pairs. For n = 36:
    1 * 36
    2 * 18
    3 * 12
    4 * 9
    6 * 6

One factor in each pair is <= sqrt(n), so we only loop up to sqrt(n).

For each i:
    n % i == 0  -> i is a factor
    n // i      -> its paired factor

If i * i == n, both factors are equal. Count or append it only once.

MEMORY TRICK
------------
LOOP -> CHECK -> PAIR -> HANDLE SQUARE

1. LOOP:   range(1, isqrt(n) + 1)
2. CHECK:  n % i == 0
3. PAIR:   n // i
4. SQUARE: if i * i == n, avoid counting/appending twice

DRY RUN — n = 36
----------------
i = 1: pair (1, 36)
i = 2: pair (2, 18)
i = 3: pair (3, 12)
i = 4: pair (4, 9)
i = 5: not divisible
i = 6: pair (6, 6), include 6 only once

Divisors:
[1, 2, 3, 4, 6, 9, 12, 18, 36]

Count:
9

COMPLEXITY
----------
CountFactors:
    Time:  O(sqrt(n))
    Space: O(1)

GetDivisors:
    Factor discovery: O(sqrt(n))
    Sorting: O(k log k), where k is the number of divisors
    Space: O(k) for the returned list

INTERVIEW EXPLANATION
---------------------
"Divisors occur in pairs. If i divides n, then n // i is also a divisor.
At least one number in each pair is at most sqrt(n), so I iterate only
up to sqrt(n). If i * i equals n, the number is a perfect square and
its square root must be handled only once. For counting, I add two for
each pair and subtract one for a perfect-square root. For listing, I
append both factors, avoid the duplicate square root, and sort."

TEST CASES
----------
CountFactors:
    5  -> 2
    25 -> 3
    36 -> 9
    1  -> 1

GetDivisors:
    5  -> [1, 5]
    25 -> [1, 5, 25]
    36 -> [1, 2, 3, 4, 6, 9, 12, 18, 36]
    1  -> [1]
"""

if __name__ == "__main__":
    count_solution = CountFactors()
    divisors_solution = GetDivisors()

    for number in [5, 25, 36, 1]:
        print(f"n = {number}")
        print("Number of factors:", count_solution.countFactors(number))
        print("Divisors:", divisors_solution.getDivisors(number))
        print()
