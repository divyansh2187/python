"""
Problem 02: Two Sum
Pattern: Hash Map / Complement Lookup

PROBLEM STATEMENT
-----------------
Given an array of integers `nums` and an integer `target`, return the
indices of two distinct elements whose values add up to target.

EXAMPLES
--------
Example 1:
    nums = [2, 7, 11, 15], target = 9
    Output: [0, 1]

Example 2:
    nums = [3, 2, 4], target = 6
    Output: [1, 2]

Example 3:
    nums = [3, 3], target = 6
    Output: [0, 1]

APPROACH
--------
Use a dictionary to store previously visited numbers and their indices.

For each current number:
1. Calculate its complement: target - current number.
2. Check whether the complement is already in the dictionary.
3. If found, return the stored index and the current index.
4. Otherwise, store the current number and its index.

WHY IT WORKS
------------
For each nums[i], the only value needed to form the target is
target - nums[i]. The dictionary contains previously visited values.
If the complement is present, a valid pair has been found. Since the
current element is stored only after the lookup, an element cannot
be paired with itself.

SOLUTION
--------
"""


class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        seen = {}

        for i in range(len(nums)):
            complement = target - nums[i]

            if complement in seen:
                return [seen[complement], i]

            seen[nums[i]] = i

        return []


"""
DRY RUN
-------
nums = [2, 7, 11, 15], target = 9

i = 0:
    current = 2
    complement = 9 - 2 = 7
    7 is not in seen.
    Store {2: 0}.

i = 1:
    current = 7
    complement = 9 - 7 = 2
    2 is in seen at index 0.
    Return [0, 1].

COMPLEXITY ANALYSIS
-------------------
Time Complexity:
    O(n) average - each element is processed once; dictionary lookup
    and insertion take O(1) average time.

Space Complexity:
    O(n) - the dictionary may store up to n elements.

INTERVIEW EXPLANATION
--------------------
"I use a hash map to store previously visited numbers and their indices.
For each number, I calculate its complement as target minus the current
number. If that complement is already in the map, I return its stored
index and the current index. Otherwise, I add the current number to the
map. This gives O(n) average time and O(n) space."

COMMON FOLLOW-UP QUESTIONS
---------------------------
1. Why check the complement before inserting the current number?
   This prevents using the same element twice and handles [3, 3].

2. Why store the index as the dictionary value?
   The problem asks for indices, not just matching values.

3. What if there is no valid pair?
   This implementation returns []. LeetCode guarantees one answer,
   but follow the return convention required by your platform.

4. What if duplicate values exist?
   The algorithm handles duplicates because a previously visited
   occurrence can be used as the complement.

5. Is sorting + two pointers better?
   For returning original indices in an unsorted array, the hash-map
   approach is generally the standard optimal solution: O(n) average.

EDGE CASES
----------
- [3, 3], target = 6 -> [0, 1].
- [-3, 4, 3, 90], target = 0 -> [0, 2].
- [0, 4, 3, 0], target = 0 -> [0, 3].
- No solution -> [] (if permitted by the platform).

REVISION CHECKLIST
------------------
[ ] Create an empty dictionary.
[ ] Calculate target - nums[i].
[ ] Check whether the complement is in the dictionary.
[ ] If found, return [stored_index, current_index].
[ ] Otherwise, store nums[i] as key and i as value.
[ ] Remember: O(n) average time and O(n) space.

MEMORY TRICK
------------
"Find the partner first; store the current number second."

PRACTICE
--------
LeetCode: Two Sum
https://leetcode.com/problems/two-sum/
"""


if __name__ == "__main__":
    solution = Solution()

    assert solution.twoSum([2, 7, 11, 15], 9) == [0, 1]
    assert solution.twoSum([3, 2, 4], 6) == [1, 2]
    assert solution.twoSum([3, 3], 6) == [0, 1]
    assert solution.twoSum([-3, 4, 3, 90], 0) == [0, 2]
    assert solution.twoSum([0, 4, 3, 0], 0) == [0, 3]
    assert solution.twoSum([1, 2, 3], 10) == []

    print("All test cases passed!")
