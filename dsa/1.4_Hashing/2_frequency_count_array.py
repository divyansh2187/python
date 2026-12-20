# ============================================================
# PROBLEM 20: FREQUENCY COUNT IN AN ARRAY
# Pattern: Frequency Array — Counting
# ============================================================
#
# Problem:
# Given an array arr of length n, count how many times each
# number from 1 to n appears.
#
# Assumption:
# Every element is in the range 1 to n, as required by this
# frequency-array approach. Check the problem constraints.
#
# Example:
# Input:  arr = [2, 3, 2, 3, 5]
# Output: [0, 2, 2, 0, 1]
#
# Explanation:
# Number 1 appears 0 times.
# Number 2 appears 2 times.
# Number 3 appears 2 times.
# Number 4 appears 0 times.
# Number 5 appears 1 time.
#
# APPROACH:
# 1. Create a frequency array of n zeros.
# 2. Traverse each number in arr.
# 3. Use number - 1 as its frequency-array index.
# 4. Increase that position by 1.
# 5. Return the frequency array.
#
# WHY IT WORKS:
# Python indexes start at 0, but the numbers we count start at 1.
# Therefore, number 1 is stored at index 0, number 2 at index 1,
# and so on. Each time a number appears, its corresponding
# frequency is increased by one.
#
# ============================================================
# SOLUTION: FREQUENCY ARRAY
# ============================================================

class Solution:
    def frequencyCount(self, arr):
        freq = [0] * len(arr)

        for i in arr:
            # Convert the number to a zero-based frequency index.
            freq[i - 1] += 1

        return freq


# ============================================================
# DRY RUN
# ============================================================
#
# Input:
# arr = [2, 3, 2, 3, 5]
#
# Initial frequency array:
# freq = [0, 0, 0, 0, 0]
#
# Read 2 -> index 2 - 1 = 1
# freq = [0, 1, 0, 0, 0]
#
# Read 3 -> index 3 - 1 = 2
# freq = [0, 1, 1, 0, 0]
#
# Read 2 -> index 2 - 1 = 1
# freq = [0, 2, 1, 0, 0]
#
# Read 3 -> index 3 - 1 = 2
# freq = [0, 2, 2, 0, 0]
#
# Read 5 -> index 5 - 1 = 4
# freq = [0, 2, 2, 0, 1]
#
# Result: [0, 2, 2, 0, 1]
#
# ============================================================
# COMPLEXITY ANALYSIS
# ============================================================
#
# Time Complexity: O(n)
# Creating n zeros takes O(n), and traversing the input array
# takes O(n). Together, the total time is O(n).
#
# Auxiliary Space Complexity: O(n)
# The frequency array stores n counters.
#
# ============================================================
# INTERVIEW EXPLANATION
# ============================================================
#
# "I created a frequency array of size n, initialized with zeros.
# I traversed the input array and used each value minus one as
# an index in the frequency array. I incremented that position
# whenever the value appeared. Subtracting one is necessary
# because the values start at 1 while Python indexes start at 0.
# The time complexity is O(n), and the auxiliary space
# complexity is O(n)."
#
# ============================================================
# COMMON INTERVIEW FOLLOW-UP QUESTIONS
# ============================================================
#
# Q1. Why initialize freq with [0] * len(arr)?
# A. We need one counter for each number from 1 to n, and each
#    counter starts at zero.
#
# Q2. Why use freq[i - 1] instead of freq[i]?
# A. The values start at 1, but Python indexes start at 0.
#
# Q3. What does += 1 do?
# A. It increases the frequency counter by one each time the
#    corresponding number is found.
#
# Q4. What is the time complexity?
# A. O(n), including initialization and traversal.
#
# Q5. What is the auxiliary space complexity?
# A. O(n), for the frequency array.
#
# Q6. What if an element is 0 or greater than n?
# A. This direct indexing approach is not valid. The problem's
#    constraints must guarantee values from 1 to n, or the code
#    must handle out-of-range values separately.
#
# Q7. Can a dictionary also count frequencies?
# A. Yes. A dictionary can count arbitrary values, while this
#    frequency array uses the known range 1 to n.
#
# ============================================================
# EDGE CASES
# ============================================================
#
# arr = [1]             -> [1]
# arr = [2, 2]          -> [0, 2]
# arr = [1, 2, 3]       -> [1, 1, 1]
# arr = [3, 3, 3]       -> [0, 0, 3]
# arr = [2, 3, 2, 3, 5] -> [0, 2, 2, 0, 1]
#
# These examples assume every value is between 1 and n.
#
# ============================================================
# REVISION CHECKLIST
# ============================================================
#
# [ ] Confirm that values are in the range 1 to n.
# [ ] Create freq = [0] * n.
# [ ] Traverse every value in arr.
# [ ] Convert the value to an index using value - 1.
# [ ] Increment the corresponding frequency.
# [ ] Return freq.
# [ ] State O(n) time and O(n) auxiliary space.
#
# MEMORY TRICK:
# Make zero counters -> Number minus one -> Increase its count.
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
        ([1], [1]),
        ([2, 2], [0, 2]),
        ([1, 2, 3], [1, 1, 1]),
        ([3, 3, 3], [0, 0, 3]),
        ([2, 3, 2, 3, 5], [0, 2, 2, 0, 1]),
    ]

    for arr, expected in test_cases:
        assert solution.frequencyCount(arr) == expected

    print("All test cases passed!")

# ============================================================
