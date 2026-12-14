"""
============================================================
             DSA #03 - LEETCODE 268: MISSING NUMBER
============================================================

PROBLEM:
An array contains distinct numbers from 0 to n.
Exactly one number is missing. Find the missing number.

LEETCODE:
https://leetcode.com/problems/missing-number/

EXAMPLE:
nums = [3, 0, 1]

Expected numbers: 0, 1, 2, 3
Expected sum:     0 + 1 + 2 + 3 = 6
Actual sum:       3 + 0 + 1     = 4
Missing number:   6 - 4         = 2


============================================================
                    WHICH DSA PATTERN?
============================================================

MAIN PATTERN:
1. Mathematical Formula (Sum of First N Natural Numbers)

SUPPORTING PATTERNS:
2. Array Traversal
3. Running Sum / Accumulator
4. Difference of Expected and Actual Values

HOW TO RECOGNIZE THIS PATTERN:
- The array contains numbers from a known continuous range.
- One number is missing.
- Calculate the expected total using a formula.
- Subtract the actual array total from the expected total.

FORMULA:
Sum from 0 to n = n * (n + 1) // 2

MEMORY TRICK:
EXPECTED SUM - ACTUAL SUM = MISSING NUMBER

============================================================
                  THE 4 SOLVING STEPS
============================================================

1. LENGTH:
   n = len(nums)

2. EXPECTED SUM:
   expected_sum = n * (n + 1) // 2

3. ACTUAL SUM:
   Traverse the array and add every element to total.

4. DIFFERENCE:
   Return expected_sum - total

============================================================
"""


class Solution:
    def missingNumber(self, nums: list[int]) -> int:

        # STEP 1: Find the array length
        n = len(nums)

        # STEP 2: Calculate the expected sum (0 to n)
        expected_sum = n * (n + 1) // 2

        # STEP 3: Calculate the actual sum
        total = 0

        for i in range(n):
            total += nums[i]

        # STEP 4: The difference is the missing number
        return expected_sum - total


# ============================================================
#                         DRY RUN
# ============================================================

nums = [3, 0, 1]

obj = Solution()
answer = obj.missingNumber(nums)

print("Array         :", nums)
print("Missing number:", answer)

# Expected output:
# Array         : [3, 0, 1]
# Missing number: 2


# ============================================================
#                    COMPLEXITY ANALYSIS
# ============================================================

# Time Complexity: O(n)
# - We traverse the array once to calculate its sum.
#
# Auxiliary Space Complexity: O(1)
# - We use only a fixed number of variables.


# ============================================================
#                    IMPORTANT PYTHON NOTE
# ============================================================

# total += nums[i]  -> Adds nums[i] to the existing total.
# total =+ nums[i]  -> Assigns positive nums[i] to total.
#
# Example:
# total = 5
# total += 3  -> total becomes 8
# total =+ 3  -> total becomes 3


# ============================================================
#                 PRACTICE WITHOUT LOOKING
# ============================================================

# 1. [3, 0, 1]                    -> 2
# 2. [0, 1]                       -> 2
# 3. [9, 6, 4, 2, 3, 5, 7, 0, 1] -> 8
# 4. [0]                          -> 1
# 5. [1]                          -> 0

# First write the solution from memory.
# Then test it with the examples above.


# ============================================================
#                    PATTERN REVISION
# ============================================================

# When you see:
# - A continuous range of numbers
# - One missing number
# - A question asking for the missing value
#
# Think:
# MATHEMATICAL SUM + ARRAY TRAVERSAL
#
# EXPECTED SUM - ACTUAL SUM = MISSING NUMBER
# ============================================================
