# ============================================================
# 26. LARGEST ELEMENT IN AN ARRAY
# Pattern: Array Traversal / Track the Maximum
# ============================================================

# PROBLEM STATEMENT
# Find and return the largest element in an array.
# Example: [4, 8, 2, 10, 5] -> 10


# 1. APPROACH
# - Assume the first element is the largest.
# - Traverse the array one element at a time.
# - If the current element is greater than the largest seen so far,
#   update the largest variable.
# - Return the largest element after the traversal.


# 2. VISUAL DIAGRAM
#
# Input: [4, 8, 2, 10, 5]
#
# Start: largest = 4
# Check 8:  8 > 4  -> largest = 8
# Check 2:  2 > 8  -> no change
# Check 10: 10 > 8 -> largest = 10
# Check 5:  5 > 10 -> no change
#
# Final largest = 10


# 3. WHY IT WORKS
# At every step, largest_element stores the maximum value seen so far.
# Whenever a bigger value is found, it is updated.
# After every element has been checked, it is the array maximum.


# 4. IMPLEMENTATION

class Solution:
    def largest(self, arr):
        # Assumes arr contains at least one element.
        largest_element = arr[0]

        for i in arr:
            if i > largest_element:
                largest_element = i

        return largest_element


# 5. DRY RUN
# Input: [4, 8, 2, 10, 5]
#
# Initial: largest_element = 4
#
# Element 4: 4 > 4 is False -> largest_element = 4
# Element 8: 8 > 4 is True  -> largest_element = 8
# Element 2: 2 > 8 is False -> largest_element = 8
# Element 10: 10 > 8 is True -> largest_element = 10
# Element 5: 5 > 10 is False -> largest_element = 10
#
# Return: 10


# 6. COMPLEXITY ANALYSIS
# Time: O(n) - every array element is checked once.
# Auxiliary Space: O(1) - only one tracking variable is used.


# 7. INTERVIEW EXPLANATION
# "I initialize a variable with the first array element. Then I
# traverse the array and compare each element with the current
# largest value. If an element is greater, I update the variable.
# At the end, I return the largest value. This takes O(n) time
# and O(1) auxiliary space."


# 8. COMMON INTERVIEW FOLLOW-UP QUESTIONS
# Q1. Why initialize with arr[0] instead of 0?
#     The array may contain only negative numbers.
# Q2. Why is the time complexity O(n)?
#     Each element is visited once.
# Q3. Why is auxiliary space O(1)?
#     The algorithm uses a fixed number of variables.
# Q4. What if the array contains duplicate maximum values?
#     The returned maximum value is still correct.
# Q5. What if the array is empty?
#     arr[0] raises IndexError. This implementation assumes
#     a non-empty array.


# 9. EDGE CASES
# One element:       [7]           -> 7
# Already sorted:    [1, 2, 3, 4]  -> 4
# Reverse sorted:    [4, 3, 2, 1]  -> 4
# Negative values:   [-8, -3, -10] -> -3
# Duplicates:        [5, 9, 9, 2]  -> 9
# All equal:         [6, 6, 6]     -> 6


# 10. REVISION CHECKLIST
# [ ] Initialize largest_element with arr[0].
# [ ] Traverse each element in the array.
# [ ] Compare i > largest_element.
# [ ] Update largest_element when a bigger value is found.
# [ ] Return largest_element.
# [ ] Time O(n), auxiliary space O(1).


# 11. MEMORY TRICK
# "Assume -> Compare -> Update -> Return."


# 12. PRACTICE LINK
# GeeksforGeeks:
# https://www.geeksforgeeks.org/problems/largest-element-in-array4009/1


# 13. TEST CASES

if __name__ == "__main__":
    solution = Solution()

    test_cases = [
        ([4, 8, 2, 10, 5], 10),
        ([7], 7),
        ([1, 2, 3, 4], 4),
        ([4, 3, 2, 1], 4),
        ([-8, -3, -10], -3),
        ([5, 9, 9, 2], 9),
        ([6, 6, 6], 6),
        ([-10, -20, -1, -5], -1),
    ]

    for values, expected in test_cases:
        result = solution.largest(values.copy())
        assert result == expected, (
            f"Failed: input={values}, expected={expected}, got={result}"
        )

    print("All Largest Element test cases passed!")
