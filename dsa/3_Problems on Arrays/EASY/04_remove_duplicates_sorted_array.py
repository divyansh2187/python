# ============================================================
# PROBLEM 06: REMOVE DUPLICATES FROM SORTED ARRAY
# ============================================================
#
# Platform: LeetCode 26
# Link: https://leetcode.com/problems/remove-duplicates-from-sorted-array/
# Difficulty: Easy
#
# PROBLEM:
# Given a sorted array, remove duplicates in-place so each unique
# element appears once.
#
# Return k, the number of unique elements.
# The first k positions must contain the unique values in sorted
# order. Values after index k - 1 do not matter.
#
# REQUIREMENTS:
# - Modify the original array.
# - Use O(1) extra space.
#
# ============================================================
# PATTERN CLASSIFICATION
# ============================================================
#
# MAIN PATTERN:
# Two Pointers — Read/Write (Slow/Fast Pointers)
#
# SUPPORTING CONCEPTS:
# - In-place array manipulation
# - Stable compaction
# - Sorted-array traversal
#
# RECOGNITION CLUES:
# - The input array is sorted.
# - Duplicate values are adjacent.
# - Keep one copy of each value.
# - Modify the original array without another collection.
#
# MEMORY TRICK:
# i = SLOW pointer: position of the last unique element.
# j = FAST pointer: scans the remaining elements.
#
# If nums[j] differs from nums[i]:
# 1. A new unique value is found.
# 2. Move i forward.
# 3. Write nums[j] at nums[i].
#
# ============================================================
# SOLUTION 1: TWO POINTERS WITH SWAPPING
# ============================================================
#
# This is your correct solution.
#
# CODE:

class Solution:
    def removeDuplicates(self, arr: list[int]) -> int:
        n = len(arr)
        i = 0

        for j in range(1, n):
            if arr[j] != arr[i]:
                i += 1
                arr[j], arr[i] = arr[i], arr[j]

        return i + 1


# ============================================================
# HOW IT WORKS
# ============================================================
#
# 1. i starts at 0 because the first element is unique.
# 2. j starts at 1 because the first element is already handled.
# 3. j scans every remaining element.
# 4. Compare arr[j] with arr[i], the last unique value.
# 5. If equal, skip the duplicate.
# 6. If different:
#       - Increment i.
#       - Swap arr[j] into arr[i].
# 7. Return i + 1 because i is an index, while the answer is a count.
#
# WHY COMPARE arr[j] WITH arr[i]?
# arr[i] is the most recently accepted unique value.
# Since the array is sorted, this comparison is sufficient.
#
# ============================================================
# DRY RUN
# ============================================================
#
# Input: [1, 1, 2, 2, 3]
# Initial: i = 0
#
# j = 1:
# arr[1] = 1, arr[0] = 1. Equal, so skip.
# Array: [1, 1, 2, 2, 3]
#
# j = 2:
# arr[2] = 2, arr[0] = 1. Different.
# Increment i to 1, then swap arr[2] and arr[1].
# Array: [1, 2, 1, 2, 3]
#
# j = 3:
# arr[3] = 2, arr[1] = 2. Equal, so skip.
# Array: [1, 2, 1, 2, 3]
#
# j = 4:
# arr[4] = 3, arr[1] = 2. Different.
# Increment i to 2, then swap arr[4] and arr[2].
# Array: [1, 2, 3, 2, 1]
#
# Return i + 1 = 3.
# First 3 elements: [1, 2, 3]
# Remaining elements do not matter.
#
# ============================================================
# SOLUTION 2: TWO POINTERS WITH DIRECT ASSIGNMENT
# ============================================================
#
# This version is slightly simpler because swapping is unnecessary.
# The old value at nums[i] is a duplicate and can be overwritten.
#
# CODE:

class DirectAssignmentSolution:
    def removeDuplicates(self, nums: list[int]) -> int:
        if not nums:
            return 0

        i = 0

        for j in range(1, len(nums)):
            if nums[j] != nums[i]:
                i += 1
                nums[i] = nums[j]

        return i + 1


# ============================================================
# COMPLEXITY ANALYSIS
# ============================================================
#
# Both two-pointer solutions:
# Time:  O(n) — each element is examined once.
# Space: O(1) — only a constant number of variables are used.
#
# Both solutions modify the original array in-place and satisfy
# the problem's constant-extra-space requirement.
#
# ============================================================
# TEST CASES
# ============================================================
#
# Input: [1]
# Return: 1
# First 1 element: [1]
#
# Input: [1, 1, 1]
# Return: 1
# First 1 element: [1]
#
# Input: [1, 2, 3]
# Return: 3
# First 3 elements: [1, 2, 3]
#
# Input: [1, 1, 2]
# Return: 2
# First 2 elements: [1, 2]
#
# Input: [0, 0, 1, 1, 2]
# Return: 3
# First 3 elements: [0, 1, 2]
#
# ============================================================
# INTERVIEW EXPLANATION
# ============================================================
#
# "Because the array is sorted, duplicate values are adjacent.
# I use two pointers: j scans the array, while i tracks the
# position of the last unique element. When nums[j] differs from
# nums[i], I advance i and write nums[j] at the new position.
# I return i + 1 as the number of unique elements. The algorithm
# runs in O(n) time and uses O(1) extra space."
#
# ============================================================
# INTERVIEW EXPLANATION — STEP-BY-STEP VERSION
# ============================================================
#
# If the interviewer asks, "Explain your approach", say:
#
# "The array is sorted, so all duplicate values appear next to
# each other. I can solve this in-place using two pointers.
#
# I keep i at the position of the last unique element, and j
# scans the array from left to right, starting at index 1.
#
# For every element at j, I compare it with the value at i.
# If both values are equal, it is a duplicate, so I do nothing.
# If they are different, I have found a new unique value:
# I increment i and place the new value at index i.
#
# After the loop, i is the index of the final unique element.
# Since array indices start at zero, the number of unique
# elements is i + 1. I return that count.
#
# This modifies the input array directly, takes O(n) time,
# and uses O(1) extra space."
#
# INTERVIEWER FOLLOW-UP QUESTIONS
#
# Q1. Why can you compare only nums[j] with nums[i]?
# A. The array is sorted. Therefore, duplicates are adjacent,
#    and nums[i] always stores the most recently accepted unique
#    value. Comparing against it is enough to detect a new value.
#
# Q2. Why does j start at 1?
# A. The first element is automatically unique. It is already
#    stored at index 0, so scanning can begin at index 1.
#
# Q3. Why do you increment i only when values are different?
# A. i marks the next position for a new unique value. A
#    duplicate must not occupy a new position in the unique prefix.
#
# Q4. Why do you return i + 1 instead of i?
# A. i is an index, not a count. For example, if the unique
#    values occupy indices 0, 1, and 2, the count is 3.
#
# Q5. Why is this O(1) extra space?
# A. I use only two pointer variables and modify the input array.
#    I do not create another array, set, or dictionary.
#
# Q6. What if the input array is empty?
# A. The direct-assignment version checks for an empty array
#    and returns 0. LeetCode 26 normally gives a non-empty array.
#
# Q7. Does the order of unique values remain unchanged?
# A. Yes. The fast pointer scans from left to right, and each
#    newly found unique value is written in that same order.
#
# ============================================================
# IMPORTANT INTERVIEW DETAIL
# ============================================================
#
# The interviewer checks only:
# - The returned count k.
# - The first k positions of the modified array.
#
# Values after index k - 1 are irrelevant. Do not waste time
# trying to clean or remove the unused tail of the array.
#
# ============================================================
# REVISION CHECKLIST
# ============================================================
#
# [ ] I know why the sorted property matters.
# [ ] I can explain what i represents.
# [ ] I can explain what j represents.
# [ ] I know why j starts at index 1.
# [ ] I know why i moves only when a new value is found.
# [ ] I know why the answer is i + 1.
# [ ] I know that only the first k positions are checked.
# [ ] I can write the solution without looking.
#
# PRACTICE LINK:
# https://leetcode.com/problems/remove-duplicates-from-sorted-array/
# ============================================================
