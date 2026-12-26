# # 128. Longest Consecutive Sequence

# ## Pattern
# Sorting / Hash Set / Sequence Expansion

# ## Problem Statement
# Given an unsorted array of integers `nums`, return the length of the longest consecutive elements sequence.

# A consecutive sequence contains numbers that differ by exactly 1. The numbers do not need to be adjacent in the original array.

# ### Example
# Input:
# `[100, 4, 200, 1, 3, 2]`

# Output:
# `4`

# Explanation:
# The longest consecutive sequence is `[1, 2, 3, 4]`.

# ---

# ## Approach 1: Sorting

# ### Your Code
# ```python
class Solution:
    def longestConsecutive(self, nums: list[int]) -> int:
        nums.sort()
        last = float("-inf")
        maxi = 0
        count = 0
        for i in range(0,len(nums)):
            if last == nums[i]-1:
                count+=1
                last = nums[i]
            elif last != nums[i]:
                count = 1
                last = nums[i]
            maxi = max(maxi , count)

        return maxi
# ```

# ### Approach
# 1. Sort the array so consecutive values appear next to each other.
# 2. Keep track of the previous distinct value using `last`.
# 3. If the current value is exactly one greater than `last`, increase `count`.
# 4. If the current value is a duplicate, leave `count` unchanged.
# 5. Otherwise, start a new sequence with `count = 1`.
# 6. Update `maxi` after each iteration.

# ### Why It Works
# After sorting, all values that belong to a consecutive sequence appear next to each other. A single traversal can therefore count each consecutive run. The duplicate check prevents repeated values from increasing the sequence length.

# ### Dry Run
# Input: `[100, 4, 200, 1, 3, 2]`

# Sorted: `[1, 2, 3, 4, 100, 200]`

# | Current number | Action | Count | Maxi |
# |---:|---|---:|---:|
# | 1 | Start a sequence | 1 | 1 |
# | 2 | Consecutive with 1 | 2 | 2 |
# | 3 | Consecutive with 2 | 3 | 3 |
# | 4 | Consecutive with 3 | 4 | 4 |
# | 100 | Start a new sequence | 1 | 4 |
# | 200 | Start a new sequence | 1 | 4 |

# Output: `4`

# ### Complexity Analysis
# - Time: `O(n log n)` — sorting dominates; the traversal is `O(n)`.
# - Auxiliary space: `O(1)` for the traversal logic, excluding the sorting implementation's internal space.

# ---

# ## Approach 2: Hash Set (Optimal Average-Time Approach)

# ### Your Code
# python
class Solution:
    def longestConsecutive(self, nums: list[int]) -> int:
        nums = set(nums)
        maxi = 0
        count = 0
        for i in nums:
            num = i
            if num-1 not in nums:
                count = 1
                while num+1 in nums:
                    count+=1
                    num += 1
            maxi = max(maxi,count)
        return maxi


# ### Approach
# 1. Convert the list into a set to remove duplicates and support average `O(1)` membership checks.
# 2. Iterate through every unique number.
# 3. Start counting only when `num - 1` is not in the set. This identifies the beginning of a sequence.
# 4. Move forward while `num + 1` exists in the set.
# 5. Update `maxi` with the longest sequence found.

# ### Why It Works
# Every consecutive sequence has exactly one starting number: the number whose predecessor is absent. The algorithm expands a sequence only from that starting number, so it does not repeatedly scan the same sequence from each of its elements.

# ### Dry Run
# Input: `[100, 4, 200, 1, 3, 2]`

# Set: `{1, 2, 3, 4, 100, 200}`

# - Start at `1`: the sequence expands as `1 → 2 → 3 → 4`; count becomes `4`.
# - `2`, `3`, and `4` are not sequence beginnings because their predecessors exist.
# - Start at `100`: no successor exists; count is `1`.
# - Start at `200`: no successor exists; count is `1`.

# Output: `4`

# ### Why the Nested While Loop Is Still O(n)
# The `while` loop does not run through the entire sequence for every number.

# The condition `num - 1 not in nums` allows expansion only from sequence beginnings. Across all outer-loop iterations, each unique number is successfully reached by the forward expansion at most once.

# For example, with `[1, 2, 3, 4, 5]`, expansion starts only at `1`, and the successful increments reach `2`, `3`, `4`, and `5`. The other numbers do not start another expansion.

# ### Complexity Analysis
# - Time: `O(n)` average.
#   - Set creation: `O(n)` average.
#   - Outer loop: `O(n)`.
#   - All successful inner-loop expansions combined: `O(n)`.
#   - Set membership: `O(1)` average.
# - Space: `O(n)` for the set.

# ---

# ## Approach Comparison

# | Metric | Sorting | Hash Set |
# |---|---|---|
# | Time | `O(n log n)` | `O(n)` average |
# | Extra space | `O(1)` traversal space* | `O(n)` |
# | Main idea | Sort, then count adjacent values | Expand only from sequence starts |
# | Duplicate handling | Skip duplicates during traversal | Set removes duplicates |

# *Sorting's internal space usage depends on the language/runtime implementation.

# ## Edge Cases

# | Input | Expected output | Reason |
# |---|---:|---|
# | `[]` | 0 | Empty input |
# | `[1]` | 1 | One number |
# | `[1, 2, 0, 1]` | 3 | Sequence is `0, 1, 2` |
# | `[5, 5, 5]` | 1 | Duplicates count once |
# | `[9, 1, 4, 7, 3, 2, 6, 5]` | 9 | Sequence is `1` through `9` |
# | `[100, 4, 200, 1, 3, 2]` | 4 | Sequence is `1` through `4` |

# ## Interview Explanation

# "I can solve this problem using sorting in `O(n log n)` time by sorting the array and counting consecutive adjacent values.

# For the optimal average-time solution, I use a Hash Set. I only expand a sequence when its predecessor is absent. This means each sequence is expanded once, giving `O(n)` average time and `O(n)` extra space."

# ## Common Follow-Up Questions

# 1. **Why use a set in the optimal approach?**
#    It removes duplicates and supports average `O(1)` membership checks.

# 2. **Why check `num - 1 not in nums`?**
#    It identifies the start of a sequence and prevents repeated scans.

# 3. **Why is the nested while loop not `O(n²)`?**
#    All successful expansions combined visit at most `n` unique numbers.

# 4. **Which approach uses less extra space?**
#    The sorting approach uses less auxiliary space for the traversal, while the Hash Set approach uses `O(n)` space.

# 5. **Which approach is optimal?**
#    The Hash Set approach has `O(n)` average time complexity.

# ## Revision Checklist

# - [ ] Explain why sorting makes consecutive values adjacent.
# - [ ] Explain how the sorting approach handles duplicates.
# - [ ] Explain why a sequence start has no predecessor.
# - [ ] Explain why the nested while loop totals `O(n)`.
# - [ ] Remember the time and space complexity of both approaches.

# ## Memory Trick

# - Sorting: **Sort first, then count adjacent consecutive values.**
# - Hash Set: **Start where there is no predecessor, then walk forward.**

# ## Practice Link
# https://leetcode.com/problems/longest-consecutive-sequence/
