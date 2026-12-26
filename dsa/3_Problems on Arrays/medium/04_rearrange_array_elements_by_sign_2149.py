"""
Problem 05: Rearrange Array Elements by Sign
LeetCode: 2149
Pattern: Two Pointers / Index Placement

PROBLEM STATEMENT
-----------------
You are given a 0-indexed integer array `nums` of even length containing
an equal number of positive and negative integers.

Rearrange the array so that:
- Every consecutive pair has one positive and one negative integer.
- The relative order of positive integers is preserved.
- The relative order of negative integers is preserved.
- The first element is positive.

Return the rearranged array.

EXAMPLE
-------
Input:
    nums = [3, 1, -2, -5, 2, -4]

Output:
    [3, -2, 1, -5, 2, -4]

APPROACH
--------
Create a result array of the same length, initially filled with zeros.

Use two pointers that represent destination indices:
- pos = 0: next available even index for a positive number.
- neg = 1: next available odd index for a negative number.

Traverse the original array from left to right:
1. If the number is negative, place it at result[neg], then increase
   neg by 2.
2. Otherwise, place it at result[pos], then increase pos by 2.

WHY IT WORKS
------------
Positive numbers are placed only at even indices and negative numbers
only at odd indices, so signs alternate and the first element is
positive. Since the input is traversed from left to right and each
sign uses its next available destination, the relative order within
each sign group is preserved.

SOLUTION
--------
"""


class Solution:
    def rearrangeArray(self, nums: list[int]) -> list[int]:
        result = [0] * len(nums)
        pos = 0
        neg = 1

        for num in nums:
            if num < 0:
                result[neg] = num
                neg += 2
            else:
                result[pos] = num
                pos += 2

        return result


"""
DRY RUN
-------
nums = [3, 1, -2, -5, 2, -4]

Start:
    result = [0, 0, 0, 0, 0, 0]
    pos = 0
    neg = 1

Number | Destination | Result after placement
-------|-------------|-----------------------
3      | index 0     | [3, 0, 0, 0, 0, 0]
1      | index 2     | [3, 0, 1, 0, 0, 0]
-2     | index 1     | [3, -2, 1, 0, 0, 0]
-5     | index 3     | [3, -2, 1, -5, 0, 0]
2      | index 4     | [3, -2, 1, -5, 2, 0]
-4     | index 5     | [3, -2, 1, -5, 2, -4]

Final output:
    [3, -2, 1, -5, 2, -4]

COMPLEXITY ANALYSIS
-------------------
Time Complexity:
    O(n) - each input element is visited once.

Space Complexity:
    O(n) - the result array stores n elements.

INTERVIEW EXPLANATION
--------------------
"I create a result array and use two destination pointers. The positive
pointer starts at index 0 and advances by 2, while the negative pointer
starts at index 1 and advances by 2. As I traverse the input from left
to right, I place each number at the next available index for its sign.
This preserves relative order and takes O(n) time."

COMMON FOLLOW-UP QUESTIONS
---------------------------
1. Why does pos start at 0 and neg at 1?
   The problem requires a positive number at index 0, followed by a
   negative number at index 1. The signs then alternate.

2. Why do both pointers increase by 2?
   Each sign occupies every other index: positives use even indices
   and negatives use odd indices.

3. Does this preserve relative order?
   Yes. The input is traversed once from left to right, and each sign
   is placed in its next available destination.

4. Can this be done in O(1) extra space?
   This straightforward stable placement method uses O(n) extra space.
   The problem's standard solution permits an auxiliary result array.

EDGE CASES
----------
- Two elements: [1, -1] -> [1, -1].
- All positive values appear before negatives in the input.
- All negative values appear before positives in the input.
- Alternating input is already in the required order.
- Repeated positive or negative values.

IMPORTANT ASSUMPTION
-------------------
This implementation assumes the constraints of LeetCode 2149:
the array has even length and contains an equal number of positive
and negative integers. Zero is not treated as positive or negative
by the problem's stated constraints.

REVISION CHECKLIST
------------------
[ ] Create result = [0] * len(nums).
[ ] Set pos = 0 and neg = 1.
[ ] Traverse nums from left to right.
[ ] Place negative values at result[neg], then neg += 2.
[ ] Place positive values at result[pos], then pos += 2.
[ ] Return result.

MEMORY TRICK
------------
"Positive goes to even; negative goes to odd; both jump by two."

PRACTICE
--------
LeetCode 2149: Rearrange Array Elements by Sign
https://leetcode.com/problems/rearrange-array-elements-by-sign/
"""


if __name__ == "__main__":
    solution = Solution()

    assert solution.rearrangeArray([3, 1, -2, -5, 2, -4]) == [3, -2, 1, -5, 2, -4]
    assert solution.rearrangeArray([1, -1]) == [1, -1]
    assert solution.rearrangeArray([-1, 1]) == [1, -1]
    assert solution.rearrangeArray([1, 2, -3, -4]) == [1, -3, 2, -4]

    print("All test cases passed!")
