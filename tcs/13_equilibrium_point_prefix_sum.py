# ============================================================
# 13. EQUILIBRIUM POINT — PREFIX SUM
# ============================================================
#
# Problem: Equilibrium Point
# Pattern: Prefix Sum
#
# Find an index where the sum of elements on the left equals
# the sum of elements on the right. Do not include the current
# element in either side.
#
# This solution returns a 0-based index. Check the platform
# statement: some versions ask for a 1-based position.
#
# CORE IDEA:
# 1. Calculate the sum of the whole array.
# 2. Keep a running sum of elements on the left.
# 3. Calculate the right sum:
#       right_sum = total - left_sum - arr[i]
# 4. If left_sum equals right_sum, return the current index.
# 5. Otherwise, add the current element to left_sum.
#
# WHY THE FORMULA WORKS:
# total = left_sum + current_element + right_sum
# Therefore:
# right_sum = total - left_sum - current_element
#
# ------------------------------------------------------------
# OPTIMAL SOLUTION
# ------------------------------------------------------------

class Solution:
    def findEquilibrium(self, arr: list[int]) -> int:
        total = sum(arr)
        left_sum = 0

        for i in range(len(arr)):
            right_sum = total - left_sum - arr[i]

            if right_sum == left_sum:
                return i

            left_sum += arr[i]

        return -1


# ------------------------------------------------------------
# DRY RUN
# ------------------------------------------------------------
#
# Input: [1, 3, 5, 2, 2]
# total = 13, left_sum = 0
#
# Index 0, current = 1:
# right_sum = 13 - 0 - 1 = 12
# Not equal. Update left_sum to 1.
#
# Index 1, current = 3:
# right_sum = 13 - 1 - 3 = 9
# Not equal. Update left_sum to 4.
#
# Index 2, current = 5:
# right_sum = 13 - 4 - 5 = 4
# left_sum equals right_sum. Return index 2.
#
# ------------------------------------------------------------
# COMPLEXITY
# ------------------------------------------------------------
#
# Time: O(n)
# sum(arr) is O(n), and the loop is O(n).
# O(n) + O(n) = O(2n) = O(n).
#
# Auxiliary space: O(1)
# Only a few variables are used; no extra array is created.
#
# ------------------------------------------------------------
# INTERVIEW EXPLANATION
# ------------------------------------------------------------
#
# "First, I calculate the total sum. Then I scan from left to
# right while keeping a running left sum. At each index, I
# calculate the right sum by subtracting the left sum and the
# current element from the total. If both side sums match, I
# return that index. Otherwise, I add the current element to
# the left sum and continue."
#
# ------------------------------------------------------------
# EDGE CASES
# ------------------------------------------------------------
#
# [5]         -> 0 (single element; both side sums are zero)
# [1, 2, 3]   -> -1 (no equilibrium point)
# [0, 1, -1]  -> 0
# [-1, 2, -1] -> 1
#
# ------------------------------------------------------------
# TEST CASES
# ------------------------------------------------------------

def run_tests():
    solution = Solution()
    test_cases = [
        ([1, 3, 5, 2, 2], 2),
        ([5], 0),
        ([1, 2, 3], -1),
        ([0, 1, -1], 0),
        ([-1, 2, -1], 1),
        ([2, 0, 0, 2], 1),
    ]

    for number, (arr, expected) in enumerate(test_cases, 1):
        result = solution.findEquilibrium(arr)
        assert result == expected, (
            f"Test {number} failed: got {result}, expected {expected}"
        )
        print(f"Test {number} passed: {result}")


if __name__ == "__main__":
    run_tests()
