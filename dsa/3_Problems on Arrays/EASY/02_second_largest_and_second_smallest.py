# ============================================================
# 27. SECOND LARGEST AND SECOND SMALLEST ELEMENTS
# Pattern: Array Traversal / Track Two Extremes
# ============================================================

# PROBLEM STATEMENT
# Find the second-largest and second-smallest DISTINCT elements
# in an array without sorting it.
#
# Return them in this order:
# [second_largest, second_smallest]
#
# Example:
# Input:  [1, 2, 4, 7, 7, 5]
# Output: [5, 2]
#
# Note:
# This implementation assumes the array contains at least two
# distinct values. If the problem allows arrays without a second
# distinct value, define the required behavior for that case.


# 1. APPROACH
# Track four values in one traversal:
# - largest: the largest value seen so far.
# - second: the second-largest DISTINCT value seen so far.
# - smallest: the smallest value seen so far.
# - sec_smallest: the second-smallest DISTINCT value seen so far.
#
# For each element:
# - Update largest and second-largest.
# - Update smallest and second-smallest.
#
# Do not sort the array.


# 2. VISUAL DIAGRAM
#
# Input: [1, 2, 4, 7, 7, 5]
#
# Largest tracking:
# 1 -> largest=1, second=-inf
# 2 -> largest=2, second=1
# 4 -> largest=4, second=2
# 7 -> largest=7, second=4
# 7 -> unchanged (duplicate maximum)
# 5 -> largest=7, second=5
#
# Smallest tracking:
# 1 -> smallest=1, sec_smallest=inf
# 2 -> smallest=1, sec_smallest=2
# 4 -> unchanged
# 7 -> unchanged
# 7 -> unchanged
# 5 -> unchanged
#
# Result: [5, 2]


# 3. WHY IT WORKS
# After processing each element:
# - largest and second contain the two greatest DISTINCT values
#   encountered so far.
# - smallest and sec_smallest contain the two least DISTINCT
#   values encountered so far.
#
# The strict comparisons prevent duplicate values from being
# treated as second-largest or second-smallest.
# Once every element has been processed, the tracked values are
# the required answers.


# 4. IMPLEMENTATION

def getSecondOrderElements(n: int, a: [int]) -> [int]:
    largest = float("-inf")
    second = float("-inf")

    smallest = float("inf")
    sec_smallest = float("inf")

    for i in a:
        # Find largest and second-largest DISTINCT values.
        if i > largest:
            second = largest
            largest = i
        elif i < largest and i > second:
            second = i

        # Find smallest and second-smallest DISTINCT values.
        if i < smallest:
            sec_smallest = smallest
            smallest = i
        elif i > smallest and i < sec_smallest:
            sec_smallest = i

    return [second, sec_smallest]


# 5. DRY RUN
# Input: [1, 2, 4, 7, 7, 5]
#
# Initial:
# largest = -inf
# second = -inf
# smallest = inf
# sec_smallest = inf
#
# Element 1:
# largest=1, second=-inf
# smallest=1, sec_smallest=inf
#
# Element 2:
# largest=2, second=1
# smallest=1, sec_smallest=2
#
# Element 4:
# largest=4, second=2
# smallest=1, sec_smallest=2
#
# Element 7:
# largest=7, second=4
# smallest=1, sec_smallest=2
#
# Element 7:
# Duplicate largest; no change.
#
# Element 5:
# largest remains 7; second becomes 5.
# smallest remains 1; sec_smallest remains 2.
#
# Return: [5, 2]


# 6. COMPLEXITY ANALYSIS
# Time: O(n) - one traversal of the array.
# Auxiliary Space: O(1) - four tracking variables.
# Sorting: Not required.


# 7. INTERVIEW EXPLANATION
# "I use a single traversal and maintain four variables:
# largest, second-largest, smallest, and second-smallest.
# Whenever I find a new maximum or minimum, I update the
# corresponding second value. Otherwise, I check whether the
# current value is a better distinct second value. Strict
# comparisons handle duplicates. The algorithm takes O(n)
# time and O(1) auxiliary space."


# 8. COMMON INTERVIEW FOLLOW-UP QUESTIONS
# Q1. Why use float('-inf') for largest and second?
#     It starts below every finite numeric array value.
#
# Q2. Why use float('inf') for smallest and sec_smallest?
#     It starts above every finite numeric array value.
#
# Q3. Why use i < largest instead of i <= largest?
#     We need the second-largest DISTINCT value. Equal maximum
#     values must not become the second-largest.
#
# Q4. Why use i > smallest instead of i >= smallest?
#     Equal minimum values must not become the second-smallest.
#
# Q5. What is the time complexity?
#     O(n), because each element is processed once.
#
# Q6. Can we solve it without sorting?
#     Yes. This single-pass approach does not sort the array.
#
# Q7. What if all elements are equal?
#     There is no second-largest or second-smallest DISTINCT value.
#     The function leaves an infinity sentinel for the missing
#     answer. Handle this according to the platform's requirements.


# 9. EDGE CASES
# Two distinct values: [1, 2]             -> [1, 2]
# Duplicates:          [1, 2, 4, 7, 7, 5] -> [5, 2]
# Negative values:     [-8, -3, -10, -1] -> [-3, -8]
# Reverse order:       [9, 7, 5, 3]       -> [7, 5]
# Repeated values:     [5, 5, 8, 8, 2, 2] -> [5, 5]
# All equal:           [4, 4, 4]          -> no second distinct values


# 10. REVISION CHECKLIST
# [ ] Initialize largest and second with negative infinity.
# [ ] Initialize smallest and sec_smallest with positive infinity.
# [ ] Update second before replacing largest.
# [ ] Update sec_smallest before replacing smallest.
# [ ] Use strict comparisons to ignore duplicates.
# [ ] Return [second, sec_smallest] in the required order.
# [ ] Time O(n), auxiliary space O(1).


# 11. MEMORY TRICK
# "New extreme? Move the old extreme into second place.
# Otherwise, check whether this value improves second place."


# 12. PRACTICE LINK
# Coding Ninjas / Code360:
# https://www.naukri.com/code360/problems/ninja-and-the-second-order-elements_6581960


# 13. TEST CASES
#
# These tests assume each array has at least two distinct values.

if __name__ == "__main__":
    test_cases = [
        ([1, 2, 4, 7, 7, 5], [5, 2]),
        ([1, 2], [1, 2]),
        ([-8, -3, -10, -1], [-3, -8]),
        ([9, 7, 5, 3], [7, 5]),
        ([5, 5, 8, 8, 2, 2], [5, 5]),
        ([10, 10, 8, 8, 5], [8, 8]),
        ([100, -100, 0, 50, -50], [50, -50]),
    ]

    for values, expected in test_cases:
        result = getSecondOrderElements(len(values), values.copy())
        assert result == expected, (
            f"Failed: input={values}, expected={expected}, got={result}"
        )

    print("All Second Order Elements test cases passed!")
