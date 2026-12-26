"""
Problem 06: Longest Consecutive Sequence (LeetCode 128)
Pattern: Hash Set / Sequence Starting Point

PROBLEM STATEMENT
-----------------
Given an unsorted integer array nums, return the length of its longest
consecutive sequence. Consecutive integers differ by exactly 1 and
do not need to be adjacent in the input array.

EXAMPLES
--------
[100, 4, 200, 1, 3, 2] -> 4  (sequence [1, 2, 3, 4])
[0, 3, 7, 2, 5, 8, 4, 6, 0, 1] -> 9
[1, 0, 1, 2] -> 3

APPROACH 1: SORTING
-------------------
Sort the array, skip duplicates, extend the count when the current
number is previous + 1, and otherwise start a new sequence.

Sorting solution: O(n log n) time.

APPROACH 2: OPTIMAL HASH SET
----------------------------
1. Convert nums to a set to remove duplicates and support average
   O(1) membership checks.
2. Iterate over the set.
3. Start counting only when num - 1 is absent. This identifies the
   beginning of a consecutive sequence.
4. Walk forward while the next number exists.
5. Update the maximum length.

WHY IT WORKS
------------
Every consecutive sequence has exactly one starting number: the
number whose predecessor is absent. Only these starting numbers
trigger a forward scan, so the same sequence is not repeatedly counted.

SORTING SOLUTION
----------------
"""


class SortingSolution:
    def longestConsecutive(self, nums: list[int]) -> int:
        if not nums:
            return 0

        nums.sort()
        last = float("-inf")
        maximum = 0
        count = 0

        for num in nums:
            if num == last:
                continue
            elif num == last + 1:
                count += 1
            else:
                count = 1

            last = num
            maximum = max(maximum, count)

        return maximum


"""
OPTIMAL HASH SET SOLUTION
-------------------------
"""


class Solution:
    def longestConsecutive(self, nums: list[int]) -> int:
        num_set = set(nums)
        maximum = 0

        for num in num_set:
            if num - 1 not in num_set:
                current = num
                count = 1

                while current + 1 in num_set:
                    current += 1
                    count += 1

                maximum = max(maximum, count)

        return maximum


"""
DRY RUN
-------
nums = [100, 4, 200, 1, 3, 2]
Set = {1, 2, 3, 4, 100, 200}

- 1: 0 is absent, so start counting: 1, 2, 3, 4. Count = 4.
- 2: 1 exists, so skip.
- 3: 2 exists, so skip.
- 4: 3 exists, so skip.
- 100: 99 is absent. Count = 1.
- 200: 199 is absent. Count = 1.

Answer: 4.

COMPLEXITY ANALYSIS
-------------------
Hash Set solution:
    Time: O(n) average.
    Space: O(n).

Sorting solution:
    Time: O(n log n).
    Extra space: Depends on Python's sorting implementation.

INTERVIEW EXPLANATION
--------------------
"I convert the array into a set for average O(1) membership checks.
I start counting only when the previous number is absent, meaning
the current number is the start of a sequence. I then count forward
and update the maximum length. This takes O(n) average time and O(n)
space."

COMMON FOLLOW-UP QUESTIONS
---------------------------
1. Why use a set?
   It removes duplicates and gives average O(1) membership checks.

2. Why check num - 1 not in the set?
   To identify the start of a sequence and avoid recounting it.

3. Why is the total time O(n), despite the inner while loop?
   Each sequence is scanned only from its unique starting number.
   Across all sequences, the total successful scans are O(n).

4. How are duplicates handled?
   The set removes duplicates automatically.

EDGE CASES
----------
- [] -> 0
- [5] -> 1
- [1, 0, 1, 2] -> 3
- [-3, -2, -1, 0] -> 4
- [10, 30, 50] -> 1
- [1, 2, 2, 3] -> 3

REVISION CHECKLIST
------------------
[ ] Convert nums to a set.
[ ] Initialize maximum = 0.
[ ] Iterate directly over the set (sets are not indexable).
[ ] Start only if num - 1 is absent.
[ ] Initialize current = num and count = 1.
[ ] While current + 1 exists, increment current and count.
[ ] Update maximum and return it.

MEMORY TRICK
------------
"Start only where the previous number is missing; then walk forward."

PRACTICE
--------
LeetCode 128:
https://leetcode.com/problems/longest-consecutive-sequence/
"""


if __name__ == "__main__":
    solution = Solution()
    sorting = SortingSolution()

    tests = [
        ([100, 4, 200, 1, 3, 2], 4),
        ([0, 3, 7, 2, 5, 8, 4, 6, 0, 1], 9),
        ([1, 0, 1, 2], 3),
        ([], 0),
        ([5], 1),
        ([-3, -2, -1, 0], 4),
        ([10, 30, 50], 1),
        ([1, 2, 2, 3], 3),
    ]

    for values, expected in tests:
        assert solution.longestConsecutive(values) == expected
        assert sorting.longestConsecutive(values.copy()) == expected

    print("All test cases passed!")
