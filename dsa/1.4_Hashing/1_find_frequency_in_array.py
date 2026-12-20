# ============================================================
# PROBLEM 19: FIND FREQUENCY OF A NUMBER IN AN ARRAY
# Pattern: Linear Search — Counting
# ============================================================
#
# Problem:
# Given an array arr and a number x, count how many times x
# appears in the array.
#
# Example:
# Input:  arr = [1, 2, 3, 2, 4, 2, 5], x = 2
# Output: 3
#
# APPROACH:
# 1. Initialize count = 0.
# 2. Visit every element in the array.
# 3. If the current element equals x, increment count.
# 4. Return count after checking the entire array.
#
# WHY IT WORKS:
# Every element is checked exactly once. Each match increases
# count by one, so the final count is the total frequency of x.
#
# ============================================================
# SOLUTION: LINEAR TRAVERSAL AND COUNTING
# ============================================================

class Solution:
    def findFrequency(self, arr, x):
        count = 0

        for num in arr:
            if num == x:
                count += 1

        return count


# ============================================================
# DRY RUN
# ============================================================
#
# Input:
# arr = [1, 2, 3, 2, 4, 2, 5]
# x = 2
#
# Initial count = 0
#
# num = 1 -> no match -> count = 0
# num = 2 -> match    -> count = 1
# num = 3 -> no match -> count = 1
# num = 2 -> match    -> count = 2
# num = 4 -> no match -> count = 2
# num = 2 -> match    -> count = 3
# num = 5 -> no match -> count = 3
#
# Result: 3
#
# ============================================================
# COMPLEXITY ANALYSIS
# ============================================================
#
# Time Complexity: O(n)
# Every element is visited once.
#
# Auxiliary Space Complexity: O(1)
# Only one counter variable is used.
#
# ============================================================
# INTERVIEW EXPLANATION
# ============================================================
#
# "I traverse the array once and maintain a counter initialized
# to zero. Whenever the current element equals the target x,
# I increment the counter. After checking all elements, I return
# the counter. The time complexity is O(n), and the auxiliary
# space complexity is O(1)."
#
# ============================================================
# COMMON INTERVIEW FOLLOW-UP QUESTIONS
# ============================================================
#
# Q1. What does frequency mean?
# A. The number of times a value appears.
#
# Q2. Why initialize count to zero?
# A. No matches have been counted before the loop starts.
#
# Q3. Why check every element?
# A. The target may appear anywhere, so all elements must be
#    checked to calculate its complete frequency.
#
# Q4. What is the time complexity?
# A. O(n), because every element is visited once.
#
# Q5. What is the auxiliary space complexity?
# A. O(1), because only a fixed number of extra variables
#    are used.
#
# Q6. What if x is not present?
# A. The counter remains zero, so the function returns 0.
#
# Q7. Can we stop after finding x once?
# A. No. We must count all occurrences, not just the first one.
#
# Q8. How can we count frequencies of many different values?
# A. Use a dictionary with each distinct number as a key and
#    its frequency as the value.
#
# ============================================================
# EDGE CASES
# ============================================================
#
# arr = [], x = 2                 -> 0
# arr = [2], x = 2                -> 1
# arr = [2, 2, 2], x = 2          -> 3
# arr = [1, 3, 5], x = 2          -> 0
# arr = [1, 2, 3, 2, 4], x = 2    -> 2
#
# ============================================================
# REVISION CHECKLIST
# ============================================================
#
# [ ] Initialize count = 0.
# [ ] Traverse every element.
# [ ] Compare each element with x.
# [ ] Increment count when the values match.
# [ ] Return count after the loop.
# [ ] State O(n) time and O(1) auxiliary space.
#
# MEMORY TRICK:
# Start at zero -> Check every element -> Count matches -> Return.
#
# Practice link:
# https://www.geeksforgeeks.org/problems/frequency-of-array-elements-1587115620/0
#
# ============================================================
# TEST CASES
# ============================================================

if __name__ == "__main__":
    solution = Solution()

    test_cases = [
        ([], 2, 0),
        ([2], 2, 1),
        ([2, 2, 2], 2, 3),
        ([1, 3, 5], 2, 0),
        ([1, 2, 3, 2, 4, 2, 5], 2, 3),
        ([1, 2, 3, 2, 4], 2, 2),
    ]

    for arr, x, expected in test_cases:
        assert solution.findFrequency(arr, x) == expected

    print("All test cases passed!")

# ============================================================
