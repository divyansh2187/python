# 35. 3Sum — All Three Approaches
# Pattern: Arrays | Hash Set | Sorting | Two Pointers
# Practice: https://leetcode.com/problems/3sum/
#
# Problem:
# Return all unique triplets [a, b, c] where a + b + c == 0.
# Each triplet must use three different indices.
#
# APPROACH 1 — BRUTE FORCE
# Try every combination of indices i < j < k. If the sum is zero, sort the
# triplet and store it as a tuple in a set. Sorting normalizes permutations;
# the set removes duplicate triplets.
# Time: O(n^3). Extra space: O(t), where t is the number of unique triplets.
#
# APPROACH 2 — HASH SET
# Fix nums[i]. For each later nums[j], calculate third = -(nums[i] + nums[j]).
# If third is in the set of previously visited values, a triplet is found.
# Add nums[j] to the set after checking. Reset the set for every new i.
# Store sorted tuples in a result set to avoid duplicates.
# Time: O(n^2) average. Extra space: O(n + t).
#
# APPROACH 3 — SORTING + TWO POINTERS
# Sort the array. Fix nums[i], then use j = i + 1 and k = n - 1.
# If total > 0, move k left (smaller value). If total < 0, move j right
# (larger value). If total == 0, save the triplet and move both pointers.
# Skip repeated i, j, and k values to avoid duplicate triplets.
# Time: O(n^2). Auxiliary space: O(1), excluding sorting details and output.
#
# Example:
# Input:  [-1, 0, 1, 2, -1, -4]
# Sorted: [-4, -1, -1, 0, 1, 2]
# Output: [[-1, -1, 2], [-1, 0, 1]]
#
# WHY TUPLES IN A SET?
# Sets require hashable values. Lists are mutable and unhashable; tuples are
# hashable. Sorting a triplet first makes different permutations identical.
#
# WHY RESET THE HASH SET FOR EACH i?
# The set should contain only values visited after the current fixed index.
# A fresh set prevents values from an earlier i from being reused incorrectly.
#
# WHY TWO-POINTER MOVEMENT WORKS
# The array is sorted. A sum that is too large needs a smaller value (move k
# left); a sum that is too small needs a larger value (move j right).
#
# DRY RUN — HASH SET
# Input: [-1, 0, 1, 2, -1, -4]. Fix the first -1:
# - Visit 0: need 1; set is empty; add 0.
# - Visit 1: need 0; 0 is already in the set, so [-1, 0, 1] is found.
# - Continue checking later values. A fresh set is created for the next i.
#
# DRY RUN — TWO POINTERS
# Sorted: [-4, -1, -1, 0, 1, 2]. Fix i at the first -1:
# - j at the second -1, k at 2: total is 0; save [-1, -1, 2].
# - Move j right and k left, then continue until they meet.
# - Later fixed values find [-1, 0, 1].
#
# INTERVIEW EXPLANATION
# "I first considered all triples using three loops, which takes O(n^3).
# I improved it by fixing one value and using a hash set to find its
# complement in O(n^2) average time. The sorting and two-pointer solution
# also takes O(n^2): after sorting, I move a pointer based on whether the
# current sum is too small or too large. I skip duplicates so each triplet
# appears only once."
#
# COMPLEXITY COMPARISON
# Brute force: O(n^3) time, O(t) extra space.
# Hash set: O(n^2) average time, O(n + t) extra space.
# Two pointers: O(n^2) time, O(1) auxiliary space excluding output.
#
# COMMON INTERVIEW QUESTIONS
# 1. Why sort each triplet in the first two approaches?
#    To normalize the order so permutations represent the same triplet.
# 2. Why convert a list to a tuple before adding it to a set?
#    Lists are unhashable; tuples are hashable.
# 3. Why reset the working set for each i?
#    It should contain only values visited after the current fixed index.
# 4. Why move k left when total > 0?
#    The sorted array means moving k left selects a smaller value.
# 5. Why move j right when total < 0?
#    Moving j right selects a larger value.
# 6. Why skip duplicates in the optimized approach?
#    To avoid generating the same triplet more than once.
# 7. Does nums.sort() modify the input?
#    Yes. Use nums = sorted(nums) to preserve the original list.
#
# PYTHON REMINDERS
# - Use sorted(arr) or arr.sort(); lists do not have an .sorted() method.
# - Avoid naming a variable sum; sum is a Python built-in.
# - Every branch in while j < k must move j or k.
# - A set stores tuples, not lists.
#
# EDGE CASES
# [] -> []
# [0] -> []
# [0, 0] -> []
# [0, 0, 0] -> [[0, 0, 0]]
# [0, 0, 0, 0] -> [[0, 0, 0]]
# [1, 2, -2, -1] -> []
# [-2, 0, 0, 2, 2] -> [[-2, 0, 2]]
#
# REVISION CHECKLIST
# [ ] Explain why three loops take O(n^3).
# [ ] Explain why a tuple can be stored in a set but a list cannot.
# [ ] Calculate third = -(nums[i] + nums[j]).
# [ ] Reset the hash set for each fixed i.
# [ ] Explain why sorting enables two-pointer movement.
# [ ] Move k left when total > 0; move j right when total < 0.
# [ ] Move both pointers after finding a valid triplet.
# [ ] Skip duplicates to prevent repeated answers.


class BruteForceSolution:
    def threeSum(self, nums: list[int]) -> list[list[int]]:
        n = len(nums)
        my_set = set()

        for i in range(n):
            for j in range(i + 1, n):
                for k in range(j + 1, n):
                    total = nums[i] + nums[j] + nums[k]
                    if total == 0:
                        my_set.add(tuple(sorted([nums[i], nums[j], nums[k]])))

        return [list(item) for item in my_set]


class HashSetSolution:
    def threeSum(self, nums: list[int]) -> list[list[int]]:
        n = len(nums)
        result = set()

        for i in range(n):
            my_set = set()
            for j in range(i + 1, n):
                third = -(nums[i] + nums[j])
                if third in my_set:
                    result.add(tuple(sorted([third, nums[i], nums[j]])))
                my_set.add(nums[j])

        return [list(item) for item in result]


class TwoPointerSolution:
    def threeSum(self, nums: list[int]) -> list[list[int]]:
        nums.sort()
        n = len(nums)
        result = []

        for i in range(n):
            if i > 0 and nums[i] == nums[i - 1]:
                continue

            j = i + 1
            k = n - 1

            while j < k:
                total = nums[i] + nums[j] + nums[k]

                if total > 0:
                    k -= 1
                elif total < 0:
                    j += 1
                else:
                    result.append([nums[i], nums[j], nums[k]])
                    j += 1
                    k -= 1

                    while j < k and nums[j] == nums[j - 1]:
                        j += 1
                    while j < k and nums[k] == nums[k + 1]:
                        k -= 1

        return result


def normalize(result):
    return {tuple(item) for item in result}


def run_tests():
    cases = [
        ([-1, 0, 1, 2, -1, -4], {(-1, -1, 2), (-1, 0, 1)}),
        ([0, 0, 0], {(0, 0, 0)}),
        ([0, 0, 0, 0], {(0, 0, 0)}),
        ([], set()),
        ([0], set()),
        ([0, 0], set()),
        ([1, 2, -2, -1], set()),
        ([-2, 0, 0, 2, 2], {(-2, 0, 2)}),
        ([-1, 0, 1, 0], {(-1, 0, 1)}),
    ]

    solutions = [
        ("Brute force", BruteForceSolution()),
        ("Hash set", HashSetSolution()),
        ("Sorting + two pointers", TwoPointerSolution()),
    ]

    for name, solution in solutions:
        for nums, expected in cases:
            actual = normalize(solution.threeSum(nums.copy()))
            assert actual == expected, (name, nums, expected, actual)
        print(f"{name}: all {len(cases)} tests passed.")


if __name__ == "__main__":
    run_tests()
