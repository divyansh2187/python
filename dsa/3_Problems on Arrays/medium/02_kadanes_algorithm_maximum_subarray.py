"""
Problem 03: Maximum Subarray
Pattern: Kadane's Algorithm / Dynamic Programming

PROBLEM STATEMENT
-----------------
Given an integer array `nums`, find the contiguous non-empty subarray
with the largest sum, and return that sum.

EXAMPLES
--------
Example 1:
    nums = [-2, 1, -3, 4, -1, 2, 1, -5, 4]
    Output: 6
    Explanation: [4, -1, 2, 1] has the largest sum: 6.

Example 2:
    nums = [1]
    Output: 1

Example 3:
    nums = [5, 4, -1, 7, 8]
    Output: 23

APPROACH
--------
Use two variables:
- current_sum: best sum of a subarray that MUST end at the current index.
- maximum_sum: best subarray sum found anywhere so far.

For each element nums[i], choose between:
1. Start a new subarray at nums[i].
2. Extend the previous subarray by adding nums[i].

Then update the best answer seen so far.

WHY IT WORKS
------------
A maximum-sum subarray ending at index i either contains the best
subarray ending at i-1, extended by nums[i], or starts fresh at nums[i].
Therefore:

    current_sum = max(nums[i], current_sum + nums[i])

Tracking the maximum current_sum at every index gives the maximum
non-empty contiguous subarray sum.

SOLUTION
--------
"""


class Solution:
    def maxSubArray(self, nums: list[int]) -> int:
        current_sum = nums[0]
        maximum_sum = current_sum

        for i in range(1, len(nums)):
            current_sum = max(current_sum + nums[i], nums[i])
            maximum_sum = max(current_sum, maximum_sum)

        return maximum_sum


"""
DRY RUN
-------
nums = [-2, 1, -3, 4, -1, 2, 1, -5, 4]

Start:
    current_sum = -2
    maximum_sum = -2

Element | current_sum calculation | current_sum | maximum_sum
--------|-------------------------|-------------|------------
1       | max(-2 + 1, 1)          | 1           | 1
-3      | max(1 - 3, -3)          | -2          | 1
4       | max(-2 + 4, 4)          | 4           | 4
-1      | max(4 - 1, -1)          | 3           | 4
2       | max(3 + 2, 2)            | 5           | 5
1       | max(5 + 1, 1)            | 6           | 6
-5      | max(6 - 5, -5)          | 1           | 6
4       | max(1 + 4, 4)            | 5           | 6

Final answer: 6
Maximum-sum subarray: [4, -1, 2, 1]

COMPLEXITY ANALYSIS
-------------------
Time Complexity:
    O(n) - the array is traversed once.

Space Complexity:
    O(1) - only two running sums are maintained.

INTERVIEW EXPLANATION
--------------------
"I use Kadane's Algorithm. At each index, I decide whether to extend
the previous subarray or start a new subarray at the current element.
I update the maximum sum seen so far after each decision. This takes
O(n) time and O(1) extra space."

COMMON FOLLOW-UP QUESTIONS
---------------------------
1. Why initialize both sums with nums[0] instead of 0?
   The subarray must be non-empty. Initializing with the first element
   correctly handles arrays containing only negative numbers.

2. What happens when all elements are negative?
   The algorithm returns the largest (least negative) element.

3. Does the subarray have to be contiguous?
   Yes. Kadane's Algorithm solves the contiguous maximum-subarray problem.

4. Can the algorithm return the actual subarray too?
   Yes. Track the current start index and the best start/end indices
   whenever maximum_sum improves.

EDGE CASES
----------
- One element: [7] -> 7.
- All negative: [-5, -2, -8, -1, -3] -> -1.
- All positive: [1, 2, 3] -> 6.
- Mixed positive and negative values.
- Maximum subarray begins or ends at an array boundary.

REVISION CHECKLIST
------------------
[ ] Initialize current_sum = nums[0].
[ ] Initialize maximum_sum = nums[0].
[ ] For each later element, choose max(current_sum + nums[i], nums[i]).
[ ] Update maximum_sum.
[ ] Return maximum_sum.
[ ] Remember the array must be non-empty for this implementation.

MEMORY TRICK
------------
"Extend or restart; then update the best."

PRACTICE
--------
LeetCode 53: Maximum Subarray
https://leetcode.com/problems/maximum-subarray/
"""


if __name__ == "__main__":
    solution = Solution()

    assert solution.maxSubArray([-2, 1, -3, 4, -1, 2, 1, -5, 4]) == 6
    assert solution.maxSubArray([1]) == 1
    assert solution.maxSubArray([5, 4, -1, 7, 8]) == 23
    assert solution.maxSubArray([-5, -2, -8, -1, -3]) == -1
    assert solution.maxSubArray([1, 2, 3]) == 6
    assert solution.maxSubArray([-2, -1]) == -1

    print("All test cases passed!")
