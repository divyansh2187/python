# ============================================================
# PROBLEM 05: FIND THE DUPLICATE NUMBER
# ============================================================
#
# Platform: LeetCode 287
# Link: https://leetcode.com/problems/find-the-duplicate-number/
# Difficulty: Medium
#
# PROBLEM:
# Given n + 1 integers, where every value is in [1, n], return
# the one repeated number.
#
# REQUIREMENTS:
# - Do not modify nums.
# - Use O(1) extra space.
#
# ============================================================
# PATTERN CLASSIFICATION
# ============================================================
#
# MAIN PATTERN:
# Floyd's Cycle Detection (Tortoise and Hare)
#
# SUPPORTING CONCEPTS:
# - Two Pointers
# - Array values used as next indices
# - Cycle detection
#
# RECOGNITION CLUES:
# - There are n + 1 values in the range [1, n].
# - One distinct number is repeated.
# - The array must not be modified.
# - Extra space must be O(1).
#
# MEMORY TRICK:
# PHASE 1: Find a meeting point inside the cycle.
# PHASE 2: Find the cycle entrance (the duplicate).
#
# Slow follows one link:
#     slow = nums[slow]
#
# Fast follows two links:
#     fast = nums[nums[fast]]
#
# IMPORTANT:
# Do not use slow += 1 or fast += 2.
# These pointers follow values in nums, not consecutive indices.
#
# ============================================================
# WHY DOES THE ARRAY FORM A CYCLE?
# ============================================================
#
# Example: nums = [1, 3, 4, 2, 2]
#
# Treat each value as the next position to visit:
#
# Current position 0 -> next position 1
# Current position 1 -> next position 3
# Current position 3 -> next position 2
# Current position 2 -> next position 4
# Current position 4 -> next position 2
#
# Path:
# 0 -> 1 -> 3 -> 2 -> 4 -> 2 -> 4 -> 2 ...
#
# The path enters a cycle at node/value 2.
# That cycle entrance identifies the duplicate number.
#
# ============================================================
# SOLUTION: FLOYD'S CYCLE DETECTION
# ============================================================
#
# PHASE 1 — FIND THE MEETING POINT
# 1. Start slow and fast at position 0.
# 2. Move slow one link.
# 3. Move fast two links.
# 4. Repeat until they meet.
#
# PHASE 2 — FIND THE CYCLE ENTRANCE
# 1. Reset slow to position 0.
# 2. Keep fast at the first meeting point.
# 3. Move both one link at a time.
# 4. Their next meeting point identifies the duplicate.
#
# CODE:

class Solution:
    def findDuplicate(self, nums: list[int]) -> int:
        slow = 0
        fast = 0

        while True:
            slow = nums[slow]
            fast = nums[nums[fast]]

            if slow == fast:
                break

        slow = 0

        while slow != fast:
            slow = nums[slow]
            fast = nums[fast]

        return slow


# ============================================================
# DRY RUN — EXAMPLE 1
# ============================================================
#
# Input:
# nums = [1, 3, 4, 2, 2]
#
# PHASE 1:
# Start: slow = 0, fast = 0
#
# Iteration 1:
# slow = nums[0] = 1
# fast = nums[nums[0]] = nums[1] = 3
# slow = 1, fast = 3
#
# Iteration 2:
# slow = nums[1] = 3
# fast = nums[nums[3]] = nums[2] = 4
# slow = 3, fast = 4
#
# Iteration 3:
# slow = nums[3] = 2
# fast = nums[nums[4]] = nums[2] = 4
# slow = 2, fast = 4
#
# Iteration 4:
# slow = nums[2] = 4
# fast = nums[nums[4]] = nums[2] = 4
# slow = 4, fast = 4
#
# The pointers meet. Phase 1 is complete.
#
# PHASE 2:
# Reset slow = 0. Keep fast = 4.
#
# Iteration 1:
# slow = nums[0] = 1
# fast = nums[4] = 2
#
# Iteration 2:
# slow = nums[1] = 3
# fast = nums[2] = 4
#
# Iteration 3:
# slow = nums[3] = 2
# fast = nums[4] = 2
#
# They meet at 2.
# Output: 2
#
# ============================================================
# YOUR ATTEMPTS — WHAT WAS RIGHT AND WRONG?
# ============================================================
#
# ATTEMPT 1: NESTED LOOPS
#
# Your approach compared each element with every later element:
#
# for i in range(n):
#     for j in range(i + 1, n):
#         if nums[i] == nums[j]:
#             return nums[i]
#
# VERDICT:
# Correct. It does not modify the array and uses O(1) extra space.
# DRAWBACK: O(n^2) time; can be slow for large arrays.
#
# ATTEMPT 2: j += 2
#
# You compared nums[i] with nums[j] and advanced j by 2.
#
# VERDICT: Incorrect.
# WHY:
# - It skips indices and may miss the duplicate.
# - j may move beyond the last valid index, causing IndexError.
# - Comparing arbitrary positions does not guarantee duplicate detection.
#
# ATTEMPT 3: DICTIONARY / HASH MAP
#
# You stored previously seen values and returned one when it appeared
# again.
#
# VERDICT:
# Correct duplicate detection, but it uses O(n) extra space.
# Therefore, it violates this problem's O(1) space requirement.
#
# A set is more suitable than a dictionary when only membership
# checking is needed, but it still uses O(n) extra space.
#
# ATTEMPT 4: FIRST FLOYD IMPLEMENTATION
#
# You correctly wrote:
#     slow = nums[slow]
#     fast = nums[nums[fast]]
#
# But then added:
#     slow += 1
#     fast += 2
#
# VERDICT: Incorrect.
# WHY: These increments move through ordinary indices. Floyd's
# pointers must follow the values stored in nums instead.
#
# You also tried:
#     while slow != fast:
#         slow += 1
#         fast += 1
#
# VERDICT: Incorrect for the same reason.
#
# CORRECT MOVEMENT:
# Phase 1:
#     slow = nums[slow]
#     fast = nums[nums[fast]]
#
# Phase 2:
#     slow = nums[slow]
#     fast = nums[fast]
#
# Do not add extra increments after these assignments.
#
# ============================================================
# COMPLEXITY COMPARISON
# ============================================================
#
# Nested loops:
# Time: O(n^2) | Space: O(1)
#
# Dictionary / set:
# Time: O(n) average | Space: O(n)
#
# Floyd's cycle detection:
# Time: O(n) | Space: O(1)
#
# Floyd's approach meets both strict problem requirements:
# - Original array remains unchanged.
# - Only constant auxiliary space is used.
#
# ============================================================
# COMMON MISTAKES TO AVOID
# ============================================================
#
# 1. Do not write slow += 1 or fast += 2.
# 2. Do not forget the second phase.
# 3. Reset slow to 0; keep fast at the first meeting point.
# 4. In phase 2, move both pointers one link at a time.
# 5. Do not use a dictionary or set when O(1) space is required.
#
# ============================================================
# TEST CASES
# ============================================================
#
# [1, 3, 4, 2, 2] -> 2
# [3, 1, 3, 4, 2] -> 3
# [3, 3, 3, 3, 3] -> 3
#
# ============================================================
# INTERVIEW EXPLANATION
# ============================================================
#
# "I treat each array value as the next position to visit, creating
# a linked-list-like structure with a cycle. I use Floyd's cycle
# detection. First, slow moves one link and fast moves two links
# until they meet. Then I reset slow to position zero and move both
# pointers one link at a time. Their next meeting point identifies
# the duplicate. This takes O(n) time and O(1) extra space without
# modifying the array."
#
# ============================================================
# REVISION CHECKLIST
# ============================================================
#
# [ ] I can explain why array values act as next positions.
# [ ] I can explain why a cycle exists.
# [ ] I know the first-phase pointer movements.
# [ ] I know why slow is reset to 0.
# [ ] I know why fast stays at the first meeting point.
# [ ] I can dry-run [1, 3, 4, 2, 2].
# [ ] I can explain why a hash map violates O(1) space.
# [ ] I can write Floyd's algorithm without looking.
#
# PRACTICE LINK:
# https://leetcode.com/problems/find-the-duplicate-number/
# ============================================================
