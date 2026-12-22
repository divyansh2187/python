# ============================================================
# PROBLEM 04: MOVE ZEROES
# ============================================================
#
# Platform: LeetCode 283
# Link: https://leetcode.com/problems/move-zeroes/
#
# PROBLEM:
# Move all zeroes to the end of the array while maintaining
# the relative order of non-zero elements.
#
# Modify the original array in-place.
#
#
# ============================================================
# PATTERN CLASSIFICATION
# ============================================================
#
# MAIN PATTERN:
# Two Pointers — Read/Write (Slow/Fast Pointers)
#
# SUPPORTING CONCEPTS:
# 1. In-place Array Manipulation
# 2. Stable Compaction
# 3. Array Traversal
#
# WHEN TO RECOGNIZE THIS PATTERN:
# - Rearrange elements in the same array.
# - Maintain the relative order of elements.
# - Avoid creating another array.
# - One pointer reads while another tracks the write position.
#
# MEMORY TRICK:
# i = READ  -> Checks every element.
# j = WRITE -> Tracks the next position for a non-zero element.
#
# Non-zero -> Place it and increment j.
# Zero     -> Do not increment j.
#
#
# ============================================================
# SOLUTION 1: BRUTE FORCE — NESTED LOOPS
# ============================================================
#
# STATUS: CORRECT, BUT NOT OPTIMAL
#
# APPROACH:
# 1. i searches for zero.
# 2. When zero is found, j searches for the next non-zero.
# 3. Move the non-zero element into the zero's position.
# 4. Put zero at the element's previous position.
# 5. break stops searching after finding the first non-zero.
#
# CODE:

class BruteForceSolution:
    def moveZeroes(self, nums: list[int]) -> None:
        n = len(nums)

        for i in range(n):
            if nums[i] == 0:
                for j in range(i + 1, n):
                    if nums[j] != 0:
                        nums[i] = nums[j]
                        nums[j] = 0
                        break


# DRAWBACKS:
# - Uses nested loops.
# - May repeatedly scan the remaining array.
# - Slower for large inputs.
#
# TIME COMPLEXITY: O(n²)
# SPACE COMPLEXITY: O(1)
#
#
# ============================================================
# SOLUTION 2: OPTIMIZED — TWO POINTERS
# ============================================================
#
# STATUS: CORRECT AND OPTIMAL
#
# APPROACH:
# 1. Initialize j = 0.
# 2. i traverses the complete array.
# 3. If nums[i] is zero, skip it.
# 4. If nums[i] is non-zero:
#       - Check whether i and j are different.
#       - Move the non-zero value to position j.
#       - Put zero at its previous position.
#       - Increment j exactly once.
#
# WHY i != j?
# If i == j, the element is already at its correct position.
# No movement is required.
#
# CODE:

class Solution:
    def moveZeroes(self, nums: list[int]) -> None:
        n = len(nums)
        j = 0

        for i in range(n):
            if nums[i] != 0:
                if i != j:
                    nums[j] = nums[i]
                    nums[i] = 0
                j += 1


# ============================================================
# DRY RUN
# ============================================================
#
# INPUT:
# [1, 2, 0, 3]
#
# INITIAL:
# j = 0
#
# STEP 1:
# i = 0, nums[i] = 1
# Non-zero found.
# i == j, so no movement.
# j becomes 1.
# Array: [1, 2, 0, 3]
#
# STEP 2:
# i = 1, nums[i] = 2
# Non-zero found.
# i == j, so no movement.
# j becomes 2.
# Array: [1, 2, 0, 3]
#
# STEP 3:
# i = 2, nums[i] = 0
# Zero found.
# Skip it. j remains 2.
# Array: [1, 2, 0, 3]
#
# STEP 4:
# i = 3, nums[i] = 3
# Non-zero found.
# i != j, so move 3 to index 2.
# Put zero at index 3.
# j becomes 3.
# Array: [1, 2, 3, 0]
#
# OUTPUT:
# [1, 2, 3, 0]
#
#
# ============================================================
# YOUR INCORRECT ATTEMPT — WHAT WENT WRONG?
# ============================================================
#
# PREVIOUS LOGIC:
#
# if nums[i] != 0:
#     if nums[j] == 0:
#         nums[j] = nums[i]
#         nums[i] = 0
#         j += 1
#     j += 1
#
# MISTAKE 1: WRONG CONDITION
# You checked nums[j] == 0.
# Correct condition: i != j.
#
# MISTAKE 2: DOUBLE INCREMENT
# You incremented j inside the if and again outside it.
# This can skip a position.
#
# MISTAKE 3: INCORRECT POINTER MOVEMENT
# j should advance only when a non-zero element is found.
# If nums[i] is zero, j must remain unchanged.
#
# FAILING EXAMPLE:
# Input: [0, 1, 2]
#
# Your incorrect logic can produce:
# [1, 0, 2]
#
# Expected:
# [1, 2, 0]
#
# IMPORTANT:
# Your brute-force solution was correct but slower.
# Your final two-pointer solution is correct and optimal.
#
#
# ============================================================
# COMPLEXITY COMPARISON
# ============================================================
#
# Brute Force:
# Time:  O(n²)
# Space: O(1)
#
# Two Pointers:
# Time:  O(n)
# Space: O(1)
#
#
# ============================================================
# TEST CASES
# ============================================================
#
# [0, 1, 0, 3, 12] -> [1, 3, 12, 0, 0]
# [0]              -> [0]
# [1, 2, 3]        -> [1, 2, 3]
# [0, 0, 1]        -> [1, 0, 0]
# [1, 0, 2, 0, 3]  -> [1, 2, 3, 0, 0]
# [0, 1, 2]        -> [1, 2, 0]
#
#
# ============================================================
# INTERVIEW EXPLANATION
# ============================================================
#
# "I use two pointers. The read pointer i traverses the array,
# while the write pointer j tracks the next position for a
# non-zero element.
#
# Whenever i finds a non-zero value, I place it at position j
# and increment j. This preserves the relative order of
# non-zero elements and modifies the array in-place.
#
# The solution takes O(n) time and O(1) auxiliary space."
#
#
# ============================================================
# REVISION CHECKLIST
# ============================================================
#
# [ ] I understand the role of i.
# [ ] I understand the role of j.
# [ ] I know why j does not move for zeroes.
# [ ] I understand why we check i != j.
# [ ] I can dry-run [0, 1, 2].
# [ ] I can explain the brute-force drawback.
# [ ] I can write the optimized solution without help.
#
# NEXT PRACTICE:
# Solve LeetCode 283 again without looking at this solution.
#
# LINK:
# https://leetcode.com/problems/move-zeroes/
# ============================================================