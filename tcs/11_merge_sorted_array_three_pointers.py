# ============================================================
# 11. MERGE SORTED ARRAY — THREE POINTERS (BACKWARD TRAVERSAL)
# ============================================================
#
# Problem: LeetCode 88 — Merge Sorted Array
# Link: https://leetcode.com/problems/merge-sorted-array/
#
# PATTERN:
# Three Pointers + Backward Traversal
#
# KEY IDEA:
# Fill nums1 from RIGHT TO LEFT. The largest remaining value
# belongs at the last available position, avoiding overwriting
# unprocessed values in nums1.
#
# POINTERS:
# i = m - 1       -> last valid element in nums1 (READ)
# j = n - 1       -> last element in nums2 (READ)
# k = m + n - 1   -> last available position in nums1 (WRITE)
#
# WHY while j >= 0?
# When j becomes -1, every nums2 element has been placed.
# Any remaining nums1 elements are already in their correct
# positions.
#
# WHY CHECK i >= 0?
# nums1 can run out of unprocessed elements first. Python allows
# negative indexing: nums1[-1] accesses the last element. The
# check prevents accidentally reading an element already placed.
#
# ------------------------------------------------------------
# OPTIMAL SOLUTION
# ------------------------------------------------------------

class Solution:
    def merge(self, nums1: list[int], m: int, nums2: list[int], n: int) -> None:
        i = m - 1
        j = n - 1
        k = m + n - 1

        while j >= 0:
            if i >= 0 and nums1[i] > nums2[j]:
                nums1[k] = nums1[i]
                i -= 1
            else:
                nums1[k] = nums2[j]
                j -= 1

            k -= 1


# ------------------------------------------------------------
# DRY RUN
# ------------------------------------------------------------
#
# Input:
# nums1 = [1, 2, 3, 0, 0, 0], m = 3
# nums2 = [2, 5, 6], n = 3
#
# Initial pointers: i = 2, j = 2, k = 5
#
# Compare 3 and 6 -> place 6:
# [1, 2, 3, 0, 0, 6]
#
# Compare 3 and 5 -> place 5:
# [1, 2, 3, 0, 5, 6]
#
# Compare 3 and 2 -> place 3:
# [1, 2, 3, 3, 5, 6]
#
# Compare 2 and 2 -> place nums2's 2:
# [1, 2, 2, 3, 5, 6]
#
# Compare 2 and 1 -> place 1:
# [1, 2, 2, 3, 5, 6]
#
# j becomes -1. Final nums1 = [1, 2, 2, 3, 5, 6]
#
# ------------------------------------------------------------
# COMPLEXITY
# ------------------------------------------------------------
#
# Time: O(m + n) — each element is processed at most once.
# Auxiliary space: O(1) — only three pointers are used.
#
# ------------------------------------------------------------
# INTERVIEW EXPLANATION
# ------------------------------------------------------------
#
# "Both arrays are sorted. I use three pointers and merge from
# the end of nums1. I compare the largest unprocessed elements
# and write the larger one at the last available position. I
# continue until all elements from nums2 have been placed. This
# avoids overwriting unprocessed values and takes O(m+n) time
# with O(1) auxiliary space."
#
# ------------------------------------------------------------
# EDGE CASES
# ------------------------------------------------------------
#
# 1. m = 0: nums1 = [0], nums2 = [1], n = 1
#    i starts at -1; the else branch copies from nums2.
#
# 2. n = 0: nums1 = [1], nums2 = [], m = 1
#    The loop does not run; nums1 is already correct.
#
# 3. nums1 values are all larger:
#    nums1 = [4, 5, 6, 0, 0, 0], nums2 = [1, 2, 3]
#
# 4. Duplicate values:
#    nums1 = [1, 2, 3, 0, 0, 0], nums2 = [2, 5, 6]
#
# ------------------------------------------------------------
# TEST CASES
# ------------------------------------------------------------

def run_tests():
    solution = Solution()
    test_cases = [
        ([1, 2, 3, 0, 0, 0], 3, [2, 5, 6], 3, [1, 2, 2, 3, 5, 6]),
        ([1], 1, [], 0, [1]),
        ([0], 0, [1], 1, [1]),
        ([4, 5, 6, 0, 0, 0], 3, [1, 2, 3], 3, [1, 2, 3, 4, 5, 6]),
        ([2, 0], 1, [1], 1, [1, 2]),
    ]

    for number, (nums1, m, nums2, n, expected) in enumerate(test_cases, 1):
        solution.merge(nums1, m, nums2, n)
        assert nums1 == expected, f"Test {number}: got {nums1}, expected {expected}"
        print(f"Test {number} passed: {nums1}")


if __name__ == "__main__":
    run_tests()
