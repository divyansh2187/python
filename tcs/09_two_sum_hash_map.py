# ============================================================
# PROBLEM 09: TWO SUM — LEETCODE 1
# Pattern: Hash Map / Complement Lookup
# ============================================================
#
# Problem:
# Given an integer array nums and a target, return the indices
# of two numbers whose sum equals the target.
#
# Each input has exactly one solution, and you may not use the
# same element twice.
#
# Example:
# nums = [2, 7, 11, 15], target = 9
# Output: [0, 1]
#
# ============================================================
# OPTIMAL APPROACH: ONE-PASS HASH MAP
# ============================================================
#
# Key idea:
# If nums[i] + another_number = target, then:
#
#     another_number = target - nums[i]
#
# The required other number is called the complement.
#
# Steps:
# 1. Create an empty dictionary.
# 2. Traverse the array from left to right.
# 3. Calculate the complement: target - nums[i].
# 4. Check whether the complement is already in the dictionary.
# 5. If found, return the current index and the stored index.
# 6. Otherwise, store the current number and its index.
#
# Dictionary format:
#     dic[number] = index
#
# ============================================================
# CORRECT SOLUTION
# ============================================================

class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        dic = {}

        for i in range(len(nums)):
            complement = target - nums[i]

            if complement in dic:
                return [i, dic[complement]]

            dic[nums[i]] = i


# ============================================================
# DRY RUN
# ============================================================
#
# Input:
# nums = [2, 7, 11, 15]
# target = 9
#
# Start:
# dic = {}
#
# i = 0:
# current number = 2
# complement = 9 - 2 = 7
# 7 is not in dic.
# Store dic[2] = 0.
# Dictionary: {2: 0}
#
# i = 1:
# current number = 7
# complement = 9 - 7 = 2
# 2 is in dic, at index 0.
# Return [1, 0].
#
# The answer contains the two required indices.
#
# ============================================================
# WHY CHECK BEFORE INSERTING?
# ============================================================
#
# We check for the complement before storing the current number.
# This prevents using the same array element twice.
#
# Example:
# nums = [3], target = 6
#
# The current element cannot be paired with itself. Since the
# dictionary is checked before insertion, no pair is returned.
#
# ============================================================
# COMPLEXITY ANALYSIS
# ============================================================
#
# Time Complexity: O(n) average
# We traverse the array once. Dictionary lookup and insertion
# take O(1) average time.
#
# Auxiliary Space Complexity: O(n)
# In the worst case, the dictionary may store n elements.
#
# ============================================================
# INTERVIEW EXPLANATION
# ============================================================
#
# "I use a hash map to solve Two Sum in one pass. For each
# element, I calculate the complement by subtracting the current
# number from the target. I check whether that complement is
# already present in the dictionary. If it is present, I return
# the current index and the index stored for that complement.
# Otherwise, I store the current number as the key and its index
# as the value. This gives O(n) average time complexity, with
# O(n) auxiliary space."
#
# ============================================================
# COMMON INTERVIEW FOLLOW-UP QUESTIONS
# ============================================================
#
# Q1. Why do we calculate target - nums[i]?
# A. Because the two numbers must add up to the target. The
#    missing number is target minus the current number.
#
# Q2. What does the dictionary store?
# A. The number is the key and its array index is the value:
#    dic[nums[i]] = i.
#
# Q3. Why check the complement before inserting the current
#    number?
# A. To avoid using the same element twice.
#
# Q4. What is the time complexity?
# A. O(n) average, because we traverse once and dictionary
#    operations take O(1) average time.
#
# Q5. What is the auxiliary space complexity?
# A. O(n), because the dictionary can store up to n elements.
#
# Q6. Can the array contain duplicate numbers?
# A. Yes. The dictionary stores a number's index, and a later
#    occurrence can use an earlier occurrence as its complement.
#
# Q7. Why not use a set?
# A. We need to return indices, not just determine whether a
#    complement exists. A dictionary stores both number and index.
#
# ============================================================
# EDGE CASES TO REMEMBER
# ============================================================
#
# [2, 7, 11, 15], target = 9  -> [0, 1]
# [3, 2, 4], target = 6      -> [1, 2]
# [3, 3], target = 6         -> [1, 0]
#
# ============================================================
# REVISION CHECKLIST
# ============================================================
#
# [ ] Calculate complement = target - nums[i].
# [ ] Check if complement is already in the dictionary.
# [ ] Return [current_index, dictionary[complement]] if found.
# [ ] Otherwise store dic[nums[i]] = i.
# [ ] Explain why lookup happens before insertion.
# [ ] State O(n) average time and O(n) auxiliary space.
#
# MEMORY TRICK:
# Find the complement -> If found, return indices.
# Otherwise, store number -> index.
#
# LeetCode:
# https://leetcode.com/problems/two-sum/
#
# ============================================================
