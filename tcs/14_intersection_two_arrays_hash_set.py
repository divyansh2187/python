# ============================================================
# 14. INTERSECTION OF TWO ARRAYS — HASH SET
# ============================================================
#
# Problem: LeetCode 349 — Intersection of Two Arrays
# Link: https://leetcode.com/problems/intersection-of-two-arrays/
#
# PATTERN:
# Hash Set / Membership Checking
#
# PROBLEM:
# Return unique values that appear in BOTH nums1 and nums2.
# Each value must appear only once. Any output order is accepted.
#
# CORE IDEA:
# 1. Put all values from nums1 into a set.
# 2. Check each value from nums2 against that set.
# 3. If it exists, add it to a result set.
# 4. Convert the result set into a list.
#
# WHY SETS?
# - A set stores unique values.
# - Membership checks take O(1) average time.
# - Adding a repeated value does not create a duplicate.
#
# ------------------------------------------------------------
# OPTIMAL SOLUTION
# ------------------------------------------------------------

class Solution:
    def intersection(self, nums1: list[int], nums2: list[int]) -> list[int]:
        seen = set()
        result = set()

        for num in nums1:
            seen.add(num)

        for num in nums2:
            if num in seen:
                result.add(num)

        return list(result)


# ------------------------------------------------------------
# DRY RUN
# ------------------------------------------------------------
#
# nums1 = [1, 2, 2, 1]
# nums2 = [2, 2]
#
# After reading nums1:
# seen = {1, 2}
#
# First nums2 value is 2:
# It exists in seen, so add it to result.
# result = {2}
#
# Second nums2 value is 2:
# It exists in seen, but result already contains 2.
# result remains {2}.
#
# Final answer = [2] (order may vary).
#
# ------------------------------------------------------------
# COMPLEXITY
# ------------------------------------------------------------
#
# Let n = len(nums1), m = len(nums2).
#
# Time: O(n + m) average.
# Building seen takes O(n); checking nums2 takes O(m).
#
# Auxiliary space: O(n + m).
# seen stores up to n unique values; result stores common
# unique values.
#
# ------------------------------------------------------------
# INTERVIEW EXPLANATION
# ------------------------------------------------------------
#
# "I put the values from the first array into a set. Then I
# traverse the second array and check whether each value exists
# in that set. If it does, I add it to a result set. The result
# set ensures every answer value is unique. Finally, I convert
# the result set to a list. The average time complexity is
# O(n+m)."
#
# ------------------------------------------------------------
# LEETCODE 349 VS 350
# ------------------------------------------------------------
#
# LeetCode 349 asks for UNIQUE common values.
# A set is suitable because duplicates are removed.
#
# LeetCode 350 asks to keep common values as many times as
# they appear in both arrays. A result set would lose duplicates.
#
# ------------------------------------------------------------
# TEST CASES
# ------------------------------------------------------------

def run_tests():
    solution = Solution()
    test_cases = [
        ([1, 2, 2, 1], [2, 2], {2}),
        ([4, 9, 5], [9, 4, 9, 8, 4], {4, 9}),
        ([1, 2, 3], [4, 5, 6], set()),
        ([1, 1, 1], [1, 1], {1}),
        ([0], [0], {0}),
    ]

    for number, (nums1, nums2, expected) in enumerate(test_cases, 1):
        result = solution.intersection(nums1, nums2)
        assert set(result) == expected, (
            f"Test {number} failed: got {result}, expected {expected}"
        )
        print(f"Test {number} passed: {result}")


if __name__ == "__main__":
    run_tests()
