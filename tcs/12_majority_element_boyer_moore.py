# ============================================================
# 12. MAJORITY ELEMENT — BOYER-MOORE VOTING ALGORITHM
# ============================================================
#
# Problem: LeetCode 169 — Majority Element
# Link: https://leetcode.com/problems/majority-element/
#
# PATTERN:
# Boyer-Moore Voting Algorithm
#
# PROBLEM:
# Return the element that appears more than floor(n / 2) times.
# The problem guarantees that a majority element always exists.
#
# CORE IDEA:
# Different values cancel each other out. The majority element
# appears more than all other values combined, so it cannot be
# completely cancelled.
#
# TRACK TWO VARIABLES:
# candidate -> current possible majority element
# count     -> candidate's current balance
#
# RULES:
# 1. If count is zero, choose the current number as candidate.
# 2. If the current number equals candidate, increase count.
# 3. Otherwise, decrease count.
#
# ------------------------------------------------------------
# OPTIMAL SOLUTION
# ------------------------------------------------------------

class Solution:
    def majorityElement(self, nums: list[int]) -> int:
        candidate = None
        count = 0

        for num in nums:
            if count == 0:
                candidate = num

            if num == candidate:
                count += 1
            else:
                count -= 1

        return candidate


# ------------------------------------------------------------
# DRY RUN
# ------------------------------------------------------------
#
# Input: [2, 2, 1, 1, 1, 2, 2]
#
# Start: candidate = None, count = 0
# num 2 -> choose candidate 2; count = 1
# num 2 -> matches candidate; count = 2
# num 1 -> different; count = 1
# num 1 -> different; count = 0
# num 1 -> choose candidate 1; count = 1
# num 2 -> different; count = 0
# num 2 -> choose candidate 2; count = 1
#
# Final candidate = 2
#
# ------------------------------------------------------------
# WHY DOES IT WORK?
# ------------------------------------------------------------
#
# Think of cancelling pairs of different values.
# Each cancellation removes one majority occurrence and one
# non-majority occurrence. Since the majority element appears
# more than n / 2 times, the other elements cannot cancel all
# of its occurrences.
#
# The problem guarantees a majority element exists. Without
# that guarantee, a second pass would be needed to verify it.
#
# ------------------------------------------------------------
# COMPLEXITY
# ------------------------------------------------------------
#
# Time: O(n) — one pass through the array.
# Auxiliary space: O(1) — only candidate and count are stored.
#
# ------------------------------------------------------------
# INTERVIEW EXPLANATION
# ------------------------------------------------------------
#
# "I use Boyer-Moore Voting. I maintain a candidate and a count.
# When count is zero, I select the current value as candidate.
# If the current value matches the candidate, I increment count;
# otherwise, I decrement it. Since the majority element appears
# more than all other elements combined, cancellation cannot
# remove all its occurrences. The final candidate is the answer.
# The algorithm takes O(n) time and O(1) auxiliary space."
#
# ------------------------------------------------------------
# TEST CASES
# ------------------------------------------------------------

def run_tests():
    solution = Solution()
    test_cases = [
        ([3, 2, 3], 3),
        ([2, 2, 1, 1, 1, 2, 2], 2),
        ([1], 1),
        ([7, 7, 5, 7, 5, 7, 7], 7),
        ([0, 0, 1, 0, 1, 0, 0], 0),
    ]

    for number, (nums, expected) in enumerate(test_cases, 1):
        result = solution.majorityElement(nums)
        assert result == expected, (
            f"Test {number} failed: got {result}, expected {expected}"
        )
        print(f"Test {number} passed: {result}")


if __name__ == "__main__":
    run_tests()
