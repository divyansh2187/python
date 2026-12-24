"""
31. MAX CONSECUTIVE ONES
LeetCode 485
Pattern: Array + Counting / Single Pass

PROBLEM STATEMENT
-----------------
Given a binary array nums (containing only 0s and 1s), return the maximum
number of consecutive 1s in the array.

Example:
    nums = [1, 1, 0, 1, 1, 1]
    Output = 3

The final three 1s form the longest consecutive sequence.


APPROACH
--------
Use two variables:
- count: number of consecutive 1s in the current sequence.
- result: maximum number of consecutive 1s found so far.

Traverse the array once:
1. If nums[i] == 1:
   - Increase count by 1.
   - Update result if count is greater.
2. Otherwise (nums[i] == 0):
   - Reset count to 0 because the current sequence of 1s has ended.

After the loop, return result.


VISUAL EXAMPLE
--------------
nums = [1, 1, 0, 1, 1, 1]

         1  1  0  1  1  1
         |--|     |-----|
         2 ones    3 ones

The longest sequence contains 3 consecutive ones.


CORRECT IMPLEMENTATION
----------------------
"""


class Solution:
    def findMaxConsecutiveOnes(self, nums: list[int]) -> int:
        n = len(nums)
        count = 0
        result = 0

        for i in range(0, n):
            if nums[i] == 1:
                count += 1
                if count > result:
                    result = count
            else:
                count = 0

        return result


"""
WHY IT WORKS
------------
- count always represents the current run of consecutive 1s.
- A 1 extends the current run.
- A 0 breaks the run, so count resets to 0.
- result stores the largest run seen at any point.
- Updating result after each 1 ensures the final maximum is not missed.

DRY RUN
-------
Input:
    nums = [1, 1, 0, 1, 1, 1]

Start:
    count = 0
    result = 0

Index | nums[i] | Action              | count | result
------|---------|---------------------|-------|-------
  0   |    1    | count += 1           |   1   |   1
  1   |    1    | count += 1           |   2   |   2
  2   |    0    | reset count = 0      |   0   |   2
  3   |    1    | count += 1           |   1   |   2
  4   |    1    | count += 1           |   2   |   2
  5   |    1    | count += 1           |   3   |   3

Return result = 3.


COMPLEXITY ANALYSIS
-------------------
Time Complexity: O(n)
- The loop visits each array element exactly once.
- Each iteration performs constant-time operations.

Auxiliary Space: O(1)
- Only count, result, and the loop index are used.
- No additional data structure is created.


INTERVIEW EXPLANATION
---------------------
"I traverse the binary array once while maintaining a current count of
consecutive ones and a maximum count. When I see a 1, I increment the current
count and update the maximum. When I see a 0, I reset the current count to
zero. At the end, I return the maximum. This gives O(n) time and O(1) extra
space."


COMMON FOLLOW-UP QUESTIONS
--------------------------
1. Why does count reset to 0 when nums[i] is 0?
   A zero breaks the current consecutive sequence of ones. The next sequence
   must start counting from zero.

2. Why does result not reset when a zero appears?
   result stores the best sequence found anywhere in the array. A later zero
   cannot make an earlier maximum invalid.

3. Why initialize count and result to 0?
   The array may contain only zeros, in which case the correct answer is 0.

4. Can we solve it without using the index?
   Yes. We can loop directly over values:
       for value in nums:
           if value == 1:
               count += 1
               result = max(result, count)
           else:
               count = 0

5. Can this be solved in O(1) extra space?
   Yes. The current solution already uses O(1) auxiliary space.


EDGE CASES
----------
- All zeros: [0, 0, 0] -> 0
- All ones: [1, 1, 1, 1] -> 4
- One element: [1] -> 1
- One element: [0] -> 0
- Longest sequence at the beginning.
- Longest sequence at the end.
- Multiple sequences with the same maximum length.
- Alternating values: [1, 0, 1, 0, 1] -> 1


REVISION CHECKLIST
------------------
[ ] Initialize count = 0.
[ ] Initialize result = 0.
[ ] Traverse every element once.
[ ] If current value is 1, increment count.
[ ] Update result when count is larger.
[ ] If current value is 0, reset count to 0.
[ ] Return result.


MEMORY TRICK
------------
"1 increases the current streak; 0 breaks it; result remembers the best."


PRACTICE LINK
-------------
LeetCode 485 – Max Consecutive Ones:
https://leetcode.com/problems/max-consecutive-ones/


TEST CASES
----------
"""
if __name__ == "__main__":
    solver = Solution()
    tests = [
        ([1, 1, 0, 1, 1, 1], 3),
        ([1, 0, 1, 1, 0, 1], 2),
        ([0, 0, 0], 0),
        ([1, 1, 1, 1], 4),
        ([1], 1),
        ([0], 0),
        ([1, 0, 1, 0, 1], 1),
        ([0, 1, 1, 1, 0, 1, 1], 3),
        ([1, 1, 0, 1, 1, 0, 1, 1], 2),
        ([0, 0, 1, 1, 1, 1, 1], 5),
    ]

    for number, (nums, expected) in enumerate(tests, start=1):
        actual = solver.findMaxConsecutiveOnes(nums)
        assert actual == expected, (
            f"Test {number} failed: expected {expected}, got {actual}"
        )

    print(f"All {len(tests)} test cases passed.")
