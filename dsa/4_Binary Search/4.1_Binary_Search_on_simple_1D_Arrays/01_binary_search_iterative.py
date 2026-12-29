# 37. Binary Search — Iterative Approach

# ## Pattern
# Binary Search | Sorted Array | Divide and Conquer

# ## Problem Statement
# Given a sorted array `nums` and a target value `target`, return the index of the target if it exists. Otherwise, return `-1`.

# Example:
# - Input: `nums = [-1, 0, 3, 5, 9, 12]`, `target = 9`
# - Output: `4`

# ## Approach
# 1. Set `low = 0` and `high = len(nums) - 1`.
# 2. Continue while `low <= high`.
# 3. Calculate `mid = (low + high) // 2`.
# 4. If `nums[mid]` equals the target, return `mid`.
# 5. If `nums[mid]` is greater than the target, search the left half: `high = mid - 1`.
# 6. Otherwise, search the right half: `low = mid + 1`.
# 7. If the loop ends, return `-1`.

# ## Visual Example

# ```text
# Index:  0   1   2   3   4   5
# Value: -1   0   3   5   9  12
#         L       M           H
# ```

# Target = `9`

# - First: `mid = (0 + 5) // 2 = 2`, and `nums[2] = 3`.
# - Since `3 < 9`, move `low` to `mid + 1`, which is `3`.
# - Next: `mid = (3 + 5) // 2 = 4`, and `nums[4] = 9`.
# - Target found at index `4`.

# ## Correct Code

# ```python
class Solution:
    def search(self, nums: list[int], target: int) -> int:
        n = len(nums)
        low = 0
        high = n - 1

        while low <= high:
            mid = (low + high) // 2

            if nums[mid] == target:
                return mid
            elif nums[mid] > target:
                high = mid - 1
            else:
                low = mid + 1

        return -1
# ```

# ## Important Line-by-Line Notes

# - `n = len(nums)`: number of elements in the array.
# - `low = 0`: first valid index.
# - `high = n - 1`: last valid index. The last index is one less than the length.
# - `while low <= high`: continue while at least one index remains in the search range.
# - `mid = (low + high) // 2`: calculate the middle index. `//` performs integer division.
# - `nums[mid] == target`: the target is found, so return its index.
# - `high = mid - 1`: the middle value is too large, so discard the middle and right side.
# - `low = mid + 1`: the middle value is too small, so discard the middle and left side.
# - `return -1`: the boundaries crossed, so the target is absent.

# ## Dry Run

# Input:

# ```python
# nums = [-1, 0, 3, 5, 9, 12]
# target = 9
# ```

# | Step | low | high | mid | nums[mid] | Decision |
# |---|---:|---:|---:|---:|---|
# | 1 | 0 | 5 | 2 | 3 | 3 < 9, set low = 3 |
# | 2 | 3 | 5 | 4 | 9 | Target found |

# Return: `4`

# ## Why It Works
# The array is sorted:
# - If the middle value is smaller than the target, all values to its left are also too small.
# - If the middle value is larger than the target, all values to its right are also too large.

# Therefore, half of the remaining search range can be discarded after each comparison.

# ## Complexity Analysis

# - **Time:** `O(log n)` — the search range is halved in each iteration.
# - **Auxiliary space:** `O(1)` — only a fixed number of variables are used.

# ## Interview Explanation
# “I use `low` and `high` to represent the current search range. I calculate the middle index and compare its value with the target. If they match, I return the index. If the middle value is greater, I move the right boundary left. Otherwise, I move the left boundary right. If the boundaries cross, the target is not present. The time complexity is O(log n), with O(1) extra space.”

# ## Common Mistakes

# 1. **Wrong loop condition**
#    - Incorrect: `while low >= high`
#    - Correct: `while low <= high`

# 2. **Wrong array variable**
#    - The parameter is named `nums`, so use `nums[mid]`, not `arr[mid]`.

# 3. **Not excluding the middle index**
#    - Use `high = mid - 1` or `low = mid + 1`, because `mid` has already been checked.

# 4. **Using `/` instead of `//`**
#    - Array indices must be integers.

# 5. **Not updating a pointer**
#    - Every unsuccessful iteration must shrink the search range; otherwise, the loop may run forever.

# ## Common Follow-up Questions

# **1. Why must the array be sorted?**

# Sorted order lets us determine which half cannot contain the target.

# **2. What happens with an empty array?**

# `low = 0` and `high = -1`, so the loop does not run and the function returns `-1`.

# **3. Why is the time complexity O(log n)?**

# Each iteration reduces the remaining search range by approximately half.

# **4. Can binary search work on a descending array?**

# Yes, but the comparison directions must be reversed.

# ## Edge Cases

# - Empty array: `[]`, target `5` → `-1`
# - One element found: `[7]`, target `7` → `0`
# - One element absent: `[7]`, target `3` → `-1`
# - First index: `[1, 3, 5]`, target `1` → `0`
# - Last index: `[1, 3, 5]`, target `5` → `2`
# - Target absent: `[1, 3, 5]`, target `4` → `-1`
# - Negative values: `[-8, -3, 0, 4]`, target `-3` → `1`

# ## Revision Checklist

# - [ ] Array is sorted.
# - [ ] `low` starts at `0`.
# - [ ] `high` starts at `len(nums) - 1`.
# - [ ] Loop condition is `low <= high`.
# - [ ] Middle index uses `//`.
# - [ ] Every unsuccessful comparison updates a boundary.
# - [ ] Return `-1` after the loop.

# ## Memory Trick
# **Equal → return. Greater → move high left. Smaller → move low right.**

# ## Practice Link
# LeetCode 704 — Binary Search:

# https://leetcode.com/problems/binary-search/

# ## Test Cases

# ```python
# solution = Solution()

# test_cases = [
#     ([-1, 0, 3, 5, 9, 12], 9, 4),
#     ([-1, 0, 3, 5, 9, 12], 2, -1),
#     ([5], 5, 0),
#     ([5], 2, -1),
#     ([], 5, -1),
#     ([1, 3, 5, 7, 9], 1, 0),
#     ([1, 3, 5, 7, 9], 9, 4),
#     ([-8, -3, 0, 4], -3, 1),
# ]

# for nums, target, expected in test_cases:
#     actual = solution.search(nums, target)
#     assert actual == expected, (
#         f"nums={nums}, target={target}: "
#         f"expected {expected}, got {actual}"
#     )

# print("All 8 test cases passed.")
# ```
