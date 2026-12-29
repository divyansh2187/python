# 38. LOWER BOUND AND FLOOR — BINARY SEARCH
#
# Pattern:
# Binary Search | Sorted Array | Boundary Search
#
# PROBLEM STATEMENT
# Given a sorted array arr and a value x, find the required index.
#
# LOWER BOUND:
# Index of the first element greater than or equal to x.
# If no such element exists, return len(arr).
#
# FLOOR:
# Index of the largest element less than or equal to x.
# If no such element exists, return -1.
#
# Both problems require an array sorted in ascending order.
#
# KEY DIFFERENCE
#
# Lower Bound = first element >= x
# Floor       = last element <= x
#
# Example:
# arr = [1, 2, 4, 6, 10], x = 5
# Lower Bound = 3, because arr[3] = 6 is the first value >= 5.
# Floor = 2, because arr[2] = 4 is the largest value <= 5.
# These solutions return indices, not values.
#
#
# APPROACH 1: LOWER BOUND
#
# Code:
class LowerBoundSolution:
    def lowerBound(self, arr: list[int], x: int) -> int:
        n = len(arr)
        low = 0
        high = n - 1
        ans = n

        while low <= high:
            mid = (low + high) // 2

            if arr[mid] >= x:
                ans = mid
                high = mid - 1
            else:
                low = mid + 1

        return ans

#
# LOWER BOUND — EXPLANATION
#
# 1. Start with low = 0 and high = n - 1.
# 2. Set ans = n. If every element is smaller than x, the insertion position
#    is after the last element, which is index n.
# 3. Calculate mid.
# 4. If arr[mid] >= x, mid is a candidate. Save it and move LEFT:
#       ans = mid
#       high = mid - 1
#    We move left because an earlier qualifying element may exist.
# 5. Otherwise arr[mid] < x, so move RIGHT:
#       low = mid + 1
# 6. Return ans.
#
# LOWER BOUND VISUAL EXAMPLE
#
# arr = [1, 2, 4, 6, 10], x = 5
#
# Index:  0   1   2   3   4
# Value:  1   2   4   6  10
#                 M
#
# mid = 2, arr[mid] = 4. Since 4 < 5, move right: low = 3.
#
# Index:  0   1   2   3   4
# Value:  1   2   4   6  10
#                     M
#
# mid = 3, arr[mid] = 6. Since 6 >= 5, save ans = 3 and move left.
# Now low = 3 and high = 2. Stop and return 3.
#
# LOWER BOUND DRY RUN
#
# Step | low | high | mid | arr[mid] | Decision          | ans
# 1    | 0   | 4    | 2   | 4        | Move right        | 5
# 2    | 3   | 4    | 3   | 6        | Save, move left   | 3
# End  | 3   | 2    | -   | -        | Stop              | 3
#
#
# APPROACH 2: FLOOR
#
# Code:
class FloorSolution:
    def findFloor(self, arr: list[int], x: int) -> int:
        n = len(arr)
        low = 0
        high = n - 1
        ans = -1

        while low <= high:
            mid = (low + high) // 2

            if arr[mid] <= x:
                ans = mid
                low = mid + 1
            else:
                high = mid - 1

        return ans

#
# FLOOR — EXPLANATION
#
# 1. Start with low = 0 and high = n - 1.
# 2. Set ans = -1 because no valid floor candidate may exist.
# 3. Calculate mid.
# 4. If arr[mid] <= x, mid is a candidate. Save it and move RIGHT:
#       ans = mid
#       low = mid + 1
#    We move right because a later, larger qualifying element may exist.
# 5. Otherwise arr[mid] > x, so move LEFT:
#       high = mid - 1
# 6. Return ans.
#
# FLOOR VISUAL EXAMPLE
#
# arr = [1, 2, 4, 6, 10], x = 5
#
# Index:  0   1   2   3   4
# Value:  1   2   4   6  10
#                 M
#
# mid = 2, arr[mid] = 4. Since 4 <= 5, save ans = 2 and move right.
#
# Index:  0   1   2   3   4
# Value:  1   2   4   6  10
#                     M
#
# mid = 3, arr[mid] = 6. Since 6 > 5, move left.
# Now low = 3 and high = 2. Stop and return 2.
#
# FLOOR DRY RUN
#
# Step | low | high | mid | arr[mid] | Decision          | ans
# 1    | 0   | 4    | 2   | 4        | Save, move right  | 2
# 2    | 3   | 4    | 3   | 6        | Move left         | 2
# End  | 3   | 2    | -   | -        | Stop              | 2
#
#
# SIDE-BY-SIDE COMPARISON
#
# Feature             | Lower Bound            | Floor
# Meaning             | First element >= x     | Last element <= x
# Candidate condition | arr[mid] >= x          | arr[mid] <= x
# Save candidate      | ans = mid              | ans = mid
# After saving        | high = mid - 1         | low = mid + 1
# Otherwise           | low = mid + 1          | high = mid - 1
# Initial answer      | n                      | -1
# Return              | Index                  | Index
#
# MEMORY TRICK
#
# LOWER BOUND: Find the FIRST value >= x. When valid, save and move LEFT.
# FLOOR: Find the LAST value <= x. When valid, save and move RIGHT.
#
#
# COMPLEXITY ANALYSIS
#
# Both approaches:
# - Time: O(log n), because the search range is halved at each step.
# - Auxiliary space: O(1), because only a fixed number of variables are used.
#
#
# IMPORTANT EDGE CASES
#
# arr = [1, 2, 4, 6, 10]
#
# x  | Lower Bound index | Floor index
# 0  | 0                 | -1
# 1  | 0                 | 0
# 5  | 3                 | 2
# 6  | 3                 | 3
# 10 | 4                 | 4
# 12 | 5                 | 4
#
# Empty array:
# - Lower Bound returns 0, which equals len(arr).
# - Floor returns -1.
#
# Duplicates:
# arr = [1, 2, 2, 2, 4], x = 2
# - Lower Bound returns index 1, the FIRST occurrence of 2.
# - Floor returns index 3, the LAST occurrence of 2.
#
#
# COMMON MISTAKES
#
# 1. Mixing up the definitions: lower bound is first >= x; floor is last <= x.
# 2. Moving the wrong direction after saving a candidate.
# 3. Using the wrong initial answer: n for lower bound, -1 for floor.
# 4. Returning the value instead of the index. Use arr[answer] if the value
#    is needed and answer is a valid index.
# 5. Applying binary search to an unsorted array.
#
#
# COMMON INTERVIEW QUESTIONS
#
# Q1. What is the difference between lower bound and floor?
# A. Lower bound finds the first value >= x. Floor finds the last value <= x.
#
# Q2. Why does lower bound move left after finding a candidate?
# A. An earlier index may also satisfy the condition.
#
# Q3. Why does floor move right after finding a candidate?
# A. A later, larger value may still satisfy the condition.
#
# Q4. What does lower bound return if x is greater than every element?
# A. len(arr), the insertion position after the final element.
#
# Q5. What does floor return if x is smaller than every element?
# A. -1, because no element is <= x.
#
#
# REVISION CHECKLIST
#
# [ ] Array is sorted in ascending order.
# [ ] Lower Bound condition is arr[mid] >= x.
# [ ] Lower Bound saves mid and moves high left.
# [ ] Lower Bound starts ans at len(arr).
# [ ] Floor condition is arr[mid] <= x.
# [ ] Floor saves mid and moves low right.
# [ ] Floor starts ans at -1.
# [ ] Both use while low <= high.
# [ ] Both return an index.
#
#
# PRACTICE LINKS
#
# GeeksforGeeks — Ceil the Floor:
# https://www.geeksforgeeks.org/problems/ceil-the-floor/1
#
# Binary Search:
# https://www.geeksforgeeks.org/binary-search/
#
#
# TEST CASES
#
# The tests below check both approaches, including duplicates and boundaries.
class TestSolution:
    def lowerBound(self, arr: list[int], x: int) -> int:
        low = 0
        high = len(arr) - 1
        ans = len(arr)

        while low <= high:
            mid = (low + high) // 2
            if arr[mid] >= x:
                ans = mid
                high = mid - 1
            else:
                low = mid + 1
        return ans

    def findFloor(self, arr: list[int], x: int) -> int:
        low = 0
        high = len(arr) - 1
        ans = -1

        while low <= high:
            mid = (low + high) // 2
            if arr[mid] <= x:
                ans = mid
                low = mid + 1
            else:
                high = mid - 1
        return ans


solution = TestSolution()

test_cases = [
    ([1, 2, 4, 6, 10], 5, 3, 2),
    ([1, 2, 4, 6, 10], 0, 0, -1),
    ([1, 2, 4, 6, 10], 12, 5, 4),
    ([1, 2, 4, 6, 10], 1, 0, 0),
    ([1, 2, 4, 6, 10], 10, 4, 4),
    ([1, 2, 2, 2, 4], 2, 1, 3),
    ([], 5, 0, -1),
    ([7], 7, 0, 0),
    ([7], 3, 0, -1),
    ([7], 9, 1, 0),
]

for arr, x, expected_lower, expected_floor in test_cases:
    actual_lower = solution.lowerBound(arr, x)
    actual_floor = solution.findFloor(arr, x)
    assert actual_lower == expected_lower, (
        f"Lower Bound failed: arr={arr}, x={x}, "
        f"expected={expected_lower}, got={actual_lower}"
    )
    assert actual_floor == expected_floor, (
        f"Floor failed: arr={arr}, x={x}, "
        f"expected={expected_floor}, got={actual_floor}"
    )

print("All 10 test cases passed for both approaches.")
